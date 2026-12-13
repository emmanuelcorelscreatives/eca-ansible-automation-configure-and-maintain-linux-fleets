#!/usr/bin/env python3
"""Offline CR-045 review: compare synthetic inputs and render in memory only."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

from jinja2 import Environment, StrictUndefined, TemplateError

TEMPLATE = Path(__file__).resolve().parents[1] / 'roles/web_service/templates/nginx.conf.j2'
EXPECTED = {
    'staging': {'stage-web-01': 8080, 'stage-web-02': 8081},
    'production': {'prod-example-01': 8080, 'prod-example-02': 8080},
}
FIELDS = {'inventory_hostname', 'web_listen_port', 'web_client_max_body_size', 'web_health_status'}


class Refusal(ValueError):
    def __init__(self, code):
        self.code = code
        super().__init__(code)


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise Refusal('DUPLICATE_KEY')
        result[key] = value
    return result


def read_fixture(path):
    try:
        with path.open('rb') as stream:
            raw = stream.read(16385)
        if len(raw) > 16384:
            raise Refusal('INPUT_TOO_LARGE')
        return json.loads(raw.decode('utf-8'), object_pairs_hook=unique_object)
    except (OSError, UnicodeError, json.JSONDecodeError, RecursionError):
        raise Refusal('INVALID_INPUT') from None


def exact_keys(value, fields):
    return type(value) is dict and value.keys() == fields


def index_fixture(data):
    if not exact_keys(data, {'change_id', 'environments'}) or data['change_id'] != 'CR-045':
        raise Refusal('INVALID_ENVELOPE')
    envs = data['environments']
    if not exact_keys(envs, EXPECTED.keys()):
        raise Refusal('ENVIRONMENT_SCOPE')
    indexed = {}
    for env, aliases in EXPECTED.items():
        if not exact_keys(envs[env], aliases.keys()):
            raise Refusal('HOST_SCOPE')
        for host, port in aliases.items():
            row = envs[env][host]
            if not exact_keys(row, FIELDS):
                raise Refusal('HOST_FIELDS')
            if (row['inventory_hostname'] != host or
                    type(row['web_listen_port']) is not int or row['web_listen_port'] != port or
                    type(row['web_health_status']) is not int or row['web_health_status'] != 200):
                raise Refusal('HOST_INVARIANTS')
            size = row['web_client_max_body_size']
            if not isinstance(size, str) or not re.fullmatch(r'[1-9][0-9]{0,2}m', size):
                raise Refusal('INVALID_BODY_LIMIT')
            indexed[env, host] = row
    return indexed


def digest(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def review(baseline, candidate):
    before, after = index_fixture(baseline), index_fixture(candidate)
    for key in before:
        env, _ = key
        if before[key]['web_client_max_body_size'] != '2m':
            raise Refusal('BASELINE_MISMATCH')
        if env == 'production' and before[key] != after[key]:
            raise Refusal('PRODUCTION_CHANGED')
    for env, host in after:
        if env == 'staging' and after[env, host]['web_client_max_body_size'] != '4m':
            raise Refusal('STAGING_CHANGE_INCOMPLETE')

    # Do not render anything unless every cross-host scope/value check passed.
    template = Environment(undefined=StrictUndefined, keep_trailing_newline=True,
                           autoescape=False).from_string(TEMPLATE.read_text(encoding='utf-8'))
    report = []
    for env, host in before:
        left = template.render(**before[env, host])
        right = template.render(**after[env, host])
        if env == 'staging':
            old_line, new_line = '        client_max_body_size 2m;', '        client_max_body_size 4m;'
            if (left.splitlines().count(old_line) != 1 or
                    right != left.replace(old_line, new_line, 1)):
                raise Refusal('RENDER_DIFF_OUT_OF_SCOPE')
        elif left != right:
            raise Refusal('PRODUCTION_RENDER_CHANGED')
        report.append({'environment': env, 'host': host,
                       'port': after[env, host]['web_listen_port'],
                       'before_limit': before[env, host]['web_client_max_body_size'],
                       'after_limit': after[env, host]['web_client_max_body_size'],
                       'before_sha256': digest(left), 'after_sha256': digest(right)})
    return {'change_id': 'CR-045', 'verdict': 'PASS_OFFLINE_ONLY', 'hosts': report}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('baseline', type=Path)
    parser.add_argument('candidate', type=Path)
    args = parser.parse_args()
    try:
        result = review(read_fixture(args.baseline), read_fixture(args.candidate))
    except Refusal as error:
        print(f'REFUSED {error.code}', file=sys.stderr)
        return 2
    except (OSError, UnicodeError, TemplateError):
        print('REFUSED TEMPLATE_ERROR', file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2))
    return 0


if __name__ == '__main__':
    sys.exit(main())
