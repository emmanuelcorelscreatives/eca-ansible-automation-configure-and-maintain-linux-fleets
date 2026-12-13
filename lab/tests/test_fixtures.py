#!/usr/bin/env python3
"""Offline only: inventory reads and --syntax-check. Never executes a playbook."""
import copy
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import yaml
from jinja2 import Environment, StrictUndefined

LAB = Path(__file__).resolve().parents[1]
REPO = LAB.parent
PREFLIGHT = LAB / 'preflight'
sys.path.insert(0, str(PREFLIGHT))
import review_candidate


def load(path):
    return yaml.safe_load(path.read_text())


def walk(tasks):
    for task in tasks:
        yield task
        for key in ('block', 'rescue', 'always'):
            yield from walk(task.get(key, []))


def check_rollout(play):
    assert play['serial'] == 1
    assert play['any_errors_fatal'] is True
    assert play['order'] == 'sorted'
    assert play['gather_facts'] is False


class Fixtures(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory(prefix='ansible-static-', dir=LAB.parent.parent)
        cls.work = Path(cls.tmp.name)
        cls.env = dict(PATH=os.environ['PATH'], HOME=str(cls.work/'home'),
                       LC_ALL='C.UTF-8', TMPDIR=str(cls.work),
                       ANSIBLE_CONFIG=str(LAB/'ansible.cfg'),
                       ANSIBLE_HOME=str(cls.work/'home'),
                       ANSIBLE_LOCAL_TEMP=str(cls.work/'local'),
                       ANSIBLE_NOCOLOR='1', ANSIBLE_HOST_KEY_CHECKING='True')
        cls.log = []

    @classmethod
    def tearDownClass(cls):
        # Only human-readable command summaries, never actual deployment output.
        for item in cls.log:
            print(item)
        cls.tmp.cleanup()

    def command(self, args, cwd=LAB):
        binary = Path(shutil.which(args[0]) or '')
        self.assertTrue(binary.is_file(), f'Missing {args[0]}; install requirements-test.txt in a private venv')
        # Guard test harness itself: no SSH, module execution or apply/check mode.
        if args[0] == 'ansible-playbook':
            self.assertIn('--syntax-check', args)
        elif args[0] == 'ansible-vault':
            self.assertIn(args[1], ('encrypt', 'view'))
            self.assertTrue(Path(args[-1]).resolve().is_relative_to(self.work))
        else:
            self.assertEqual(args[0], 'ansible-inventory')
            self.assertIn('--list', args)
        p = subprocess.run(args, cwd=cwd, env=self.env, text=True,
                           capture_output=True, timeout=30)
        self.log.append(f'{" ".join(args)} => exit {p.returncode}')
        self.assertEqual(p.returncode, 0,
                         'Synthetic Vault CLI failure (output suppressed)' if args[0] == 'ansible-vault'
                         else p.stdout + p.stderr)
        return p.stdout

    def test_all_yaml_parses(self):
        paths = list(LAB.rglob('*.yml')) + list(REPO.glob('modules/**/resources/*.yml'))
        for path in paths:
            with self.subTest(path=path):
                self.assertIsNotNone(load(path))
        self.assertEqual(len(list(REPO.glob('modules/**/resources/*.yml'))), 11)

    def test_inventory_resolution_and_environment_separation(self):
        results = {}
        for env in ('staging', 'production'):
            data=json.loads(self.command(['ansible-inventory', '-i',
                         f'inventories/{env}/hosts.yml', '--list']))
            results[env]=data['_meta']['hostvars']
        fixture = json.loads((PREFLIGHT/'inputs/baseline.json').read_text())['environments']
        for env, hosts in results.items():
            self.assertEqual(set(hosts), set(fixture[env]))
            for host, values in hosts.items():
                self.assertEqual(fixture[env][host], {
                    'inventory_hostname': host,
                    'web_listen_port': values['web_listen_port'],
                    'web_client_max_body_size': values['web_client_max_body_size'],
                    'web_health_status': load(LAB/'roles/web_service/defaults/main.yml')['web_health_status'],
                })
        staging, production=results['staging'], results['production']
        self.assertEqual(set(staging), {'stage-web-01', 'stage-web-02'})
        self.assertEqual(staging['stage-web-01']['web_listen_port'], 8080)
        self.assertEqual(staging['stage-web-02']['web_listen_port'], 8081)
        self.assertFalse(set(staging) & set(production))
        for values in [*staging.values(), *production.values()]:
            self.assertTrue(values['ansible_host'].endswith('.invalid'))
            self.assertEqual(values['ansible_connection'], 'ssh')
            self.assertEqual(values['web_client_max_body_size'], '2m')
        self.assertFalse(staging['stage-web-01']['disposable_fleet_approved'])
        inventory_copy = self.work/'inventories'
        for env in ('staging', 'production'):
            shutil.copytree(LAB/'inventories'/env, inventory_copy/env)
        stage_vars = inventory_copy/'staging/group_vars/web.yml'
        stage_vars.write_text(stage_vars.read_text().replace('2m', '4m'))
        for env, limit in [('staging', '4m'), ('production', '2m')]:
            data=json.loads(self.command(['ansible-inventory', '-i',
                             str(inventory_copy/env/'hosts.yml'), '--list']))
            self.assertEqual({v['web_client_max_body_size'] for v in data['_meta']['hostvars'].values()}, {limit})

    def test_lab_syntax_only(self):
        for play in ('site.yml', 'verify.yml', 'rollout.yml'):
            self.command(['ansible-playbook', '-i', 'inventories/staging/hosts.yml', play, '--syntax-check'])

    def test_original_lesson_playbooks_syntax_only(self):
        dest=self.work/'originals'
        dest.mkdir(exist_ok=True)
        # Synthetic public values solely for parsing missing vars_files; no Vault claim.
        for name in ('secret.yml', 'vault.yml'):
            (dest/name).write_text('demo_secret: PUBLIC-STATIC-FIXTURE\ntest_secret: PUBLIC-STATIC-FIXTURE\n')
        inventory=LAB/'inventories/staging/hosts.yml'
        for path in sorted(REPO.glob('modules/**/resources/*.yml')):
            if path.name == '01-inventory-staging.yml':
                self.command(['ansible-inventory', '-i', str(path), '--list'])
                continue
            target=dest/(path.parent.parent.name+'-'+path.name)
            shutil.copyfile(path,target)
            self.command(['ansible-playbook', '-i', str(inventory), str(target), '--syntax-check'], cwd=dest)

    def test_rendered_expected_values_and_staging_change(self):
        env=Environment(undefined=StrictUndefined, keep_trailing_newline=True)
        template=env.from_string((LAB/'roles/web_service/templates/nginx.conf.j2').read_text())
        defaults=load(LAB/'roles/web_service/defaults/main.yml')
        for port,host in [(8080, 'stage-web-01'),(8081, 'stage-web-02')]:
            text=template.render(**(defaults | {'web_listen_port':port,'inventory_hostname':host}))
            self.assertIn(f'listen 127.0.0.1:{port};',text)
            self.assertIn('client_max_body_size 2m;',text)
            self.assertIn(f'return 200 "{host}\\n";',text)
            changed=template.render(**(defaults | {'web_listen_port':port,'inventory_hostname':host,
                                                'web_client_max_body_size':'4m'}))
            self.assertEqual(changed, text.replace('client_max_body_size 2m;', 'client_max_body_size 4m;'))
        bad=template.render(**(defaults | {'inventory_hostname':'stage-web-01','web_health_status':503}))
        self.assertIn('return 503',bad)

    def test_guards_and_rollout_negative_mutations(self):
        for name in ('site.yml','rollout.yml'):
            play=load(LAB/name)[0]
            check_rollout(play)
            for key, bad in [('serial',2),('any_errors_fatal',False),('order','inventory'),('gather_facts',True)]:
                mutated=copy.deepcopy(play); mutated[key]=bad
                with self.assertRaises(AssertionError):
                    check_rollout(mutated)
        for name in ('site.yml','rollout.yml','verify.yml'):
            play=load(LAB/name)[0]
            self.assertEqual(play['pre_tasks'][0]['ansible.builtin.import_tasks'],'guard.yml')
        guard=load(LAB/'guard.yml')[0]
        assertions='\n'.join(guard['ansible.builtin.assert']['that'])
        for token in ('disposable_fleet_approved', 'production', 'staging', 'ssh', '.invalid', '127.'):
            self.assertIn(token, assertions)
        baseline=load(LAB/'roles/web_service/tasks/main.yml')
        template=next(t for t in baseline if 'ansible.builtin.template' in t)
        self.assertEqual(template['ansible.builtin.template']['validate'],'/usr/sbin/nginx -t -c %s')
        tasks=load(LAB/'roles/web_service/tasks/rollout.yml')
        block=next(t for t in tasks if 'block' in t)
        self.assertIn('ansible.builtin.fail',block['rescue'][-1])
        self.assertIn('ansible.builtin.import_tasks',block['rescue'][-2])
        for task in walk(tasks):
            self.assertNotIn('ignore_errors',task)
        restore=block['rescue'][0]['ansible.builtin.copy']
        self.assertIn('known_good.content', restore['content'])
        self.assertIn('validate',restore)

    def test_private_synthetic_vault_cli_roundtrip(self):
        import secrets
        password = self.work/'synthetic-password'
        fd = os.open(password, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, 'w') as file:
            file.write(secrets.token_hex(24)+'\n')
        payload = self.work/'synthetic-payload.yml'
        clear = 'demo_secret: PUBLIC-FIXTURE-NOT-A-CREDENTIAL\n'
        payload.write_text(clear)
        args = ['--vault-password-file', str(password), str(payload)]
        self.command(['ansible-vault', 'encrypt', *args])
        cipher = payload.read_text()
        self.assertTrue(cipher.startswith('$ANSIBLE_VAULT;'))
        self.assertNotIn('PUBLIC-FIXTURE-NOT-A-CREDENTIAL', cipher)
        self.assertTrue(self.command(['ansible-vault', 'view', *args]) == clear, 'Synthetic round-trip mismatch')

    def test_candidate_review_cli_exact_output_and_refusals(self):
        fixtures = PREFLIGHT/'inputs'
        def run(candidate):
            return subprocess.run([sys.executable, str(PREFLIGHT/'review_candidate.py'),
                                   str(fixtures/'baseline.json'), str(candidate)],
                                  cwd=self.work, env=self.env, capture_output=True,
                                  text=True, timeout=10)
        good = run(fixtures/'candidate-good.json')
        self.assertEqual((good.returncode, good.stderr), (0, ''))
        self.assertEqual(good.stdout, (PREFLIGHT/'expected-good.json').read_text())
        malformed = self.work/'preflight-duplicate.json'
        malformed.write_text('{"change_id":"CR-045","change_id":"CR-045"}')
        for candidate, code in [
            (fixtures/'candidate-production-spill.json', 'PRODUCTION_CHANGED'),
            (fixtures/'candidate-partial.json', 'STAGING_CHANGE_INCOMPLETE'),
            (fixtures/'candidate-wrong-port.json', 'HOST_INVARIANTS'),
            (malformed, 'DUPLICATE_KEY'),
        ]:
            with self.subTest(candidate=candidate.name):
                result = run(candidate)
                self.assertEqual((result.returncode, result.stdout, result.stderr),
                                 (2, '', f'REFUSED {code}\n'))

    def test_candidate_review_fails_before_render_and_catches_template_drift(self):
        inputs = PREFLIGHT/'inputs'
        before = review_candidate.read_fixture(inputs/'baseline.json')
        good = review_candidate.read_fixture(inputs/'candidate-good.json')
        for mutate, code in [
            (lambda env: env['staging'].pop('stage-web-02'), 'HOST_SCOPE'),
            (lambda env: env['staging']['stage-web-01'].update(extra='ignored?'), 'HOST_FIELDS'),
            (lambda env: env['staging']['stage-web-01'].update(web_listen_port='8080'), 'HOST_INVARIANTS'),
            (lambda env: env['staging']['stage-web-01'].update(web_client_max_body_size='4m;'), 'INVALID_BODY_LIMIT'),
        ]:
            bad = copy.deepcopy(good)
            mutate(bad['environments'])
            with self.subTest(refusal=code), patch.object(review_candidate, 'TEMPLATE') as template:
                with self.assertRaisesRegex(review_candidate.Refusal, '^'+code+'$'):
                    review_candidate.review(before, bad)
                template.read_text.assert_not_called()
        # A second consumption of the new variable would change an unapproved line.
        altered = self.work/'preflight-altered.j2'
        altered.write_text(review_candidate.TEMPLATE.read_text()+'# {{ web_client_max_body_size }}\n')
        with patch.object(review_candidate, 'TEMPLATE', altered):
            with self.assertRaisesRegex(review_candidate.Refusal, '^RENDER_DIFF_OUT_OF_SCOPE$'):
                review_candidate.review(before, good)

    def test_resource_shell_is_parseable_without_running(self):
        script=next(REPO.glob('modules/**/37-*/resources/01-setup.sh'))
        p=subprocess.run(['bash','-n',str(script)],capture_output=True,text=True,timeout=10)
        self.assertEqual(p.returncode,0,p.stderr)

if __name__ == '__main__':
    unittest.main(verbosity=2)
