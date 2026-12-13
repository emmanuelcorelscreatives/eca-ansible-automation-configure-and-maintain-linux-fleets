# Coherent, offline-reviewable Ansible lab successor

This folder supplies real files rather than prose-wrapped snippets. It is an
**opt-in successor** to the individual lesson examples, not evidence that any
fleet was deployed. Earlier lesson resources remain lesson-specific (their host
aliases, paths and ports differ). Never mix them into this working tree by filename.

## Safety and setup

The checked-in staging and production inventories contain `.invalid` names,
SSH connections and no credentials. Production is **comparison data only**.
No inventory is selected by default. The `guard.yml` assertion precedes remote
facts, packages and services and rejects unapproved, production, local and
placeholder targets. This is an accident guard, not a security sandbox: do not
bypass it with tags, extra vars, `--start-at-task`, or connection overrides.

Start from the complete repository root obtained through the
[ZIP or Git acquisition steps](../README.md#acquire-the-complete-materials-on-ubuntu).
Local review requires Python 3.12 and a private virtual environment.

On Ubuntu 24.04 using its distribution Python 3.12, Python being present does
not imply that virtual-environment bootstrapping is installed. Before either
`python3 -m venv` here or `python3.12 -m venv` in lesson 21, an authorized lab
administrator must provide the matching **`python3.12-venv`** package (the
`python3-venv` metapackage also selects the distribution-default version):

```sh
# Administrator prerequisite on an approved learner machine only
sudo apt install python3.12-venv
```

Without sudo or package-management permission, ask the administrator and stop;
do not use `sudo pip`, `--without-pip`, or disable system Python protections.
If apt cannot locate the package, have the administrator check the configured
Ubuntu repositories and package metadata. For a separately installed Python,
ask for that interpreter's matching venv/ensurepip support instead of assuming
the Ubuntu package will repair it.

Confirm `python3 --version` reports Python 3.12 before the sequence below.
If venv reports **ensurepip is not available**, stop: installing Python packages
with pip cannot fix that missing OS prerequisite. After the administrator fixes
it, use a fresh environment directory; if `.venv` is left by a failed attempt,
rename that directory first and retain it until the new setup works. Do not
reuse a partial environment or delete an existing working one. Run the following
as your normal user from the acquired repository root, not with sudo:

```sh
cd lab
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-test.txt
PATH="$PWD/.venv/bin:$PATH" .venv/bin/python tests/test_fixtures.py
```

This test runner invokes **only inventory listing, playbook syntax checks,
Jinja rendering, YAML parsing, static assertions, `bash -n`, and a synthetic Vault CLI round-trip**. It never runs
playbook tasks, not even with `--check`. Expected result: ten unittest cases
pass. The exact test count and tools are recorded in the owner evidence.
The script creates and deletes a unique test directory alongside this repo.
No SSH, Nginx process, host mutation or listening socket is needed.

Optional later execution belongs only on **two separately approved disposable
Ubuntu 24.04 systemd VMs**, with verified SSH host keys, remote Python 3,
authorized sudo and package access. Installation replaces the complete Nginx
configuration: do not use a shared or existing useful web server. The endpoint
binds remote loopback; controller curl is not a valid health check. External
roles/collections are not required. This owner batch does not create VMs,
connect to them or run these playbooks.

For an approved future lab, copy `inventories/staging/` into ignored
`inventories/disposable/`, retain the `staging` and `web` groups, change only
the two target addresses, add a non-secret SSH user and set
`disposable_fleet_approved: true` **in that copied inventory**. Keep
`stage-web-01` and `stage-web-02` aliases for the canary rehearsal. Never copy
production entries. Store private keys and sudo/Vault secrets outside Git.
Check the following from this folder before any authorized execution:

```sh
.venv/bin/ansible-inventory -i inventories/disposable/hosts.yml --graph
.venv/bin/ansible-playbook -i inventories/disposable/hosts.yml site.yml --list-hosts
.venv/bin/ansible-playbook -i inventories/disposable/hosts.yml site.yml --syntax-check
```

The host list must contain exactly the two approved disposable aliases, with
addresses verified independently. Syntax and list-hosts do not evaluate the
runtime guard or demonstrate reachability, escalation or service health.

## Offline learner route

[CR-045 candidate validation](preflight/README.md) includes complete synthetic
inputs, a fail-closed checker, expected reports and worked solutions. It does
not need approved VMs or any connection.

## Exact paths and curriculum alignment

| Lessons | Fixture / exercise | Expected check (not executed fleet evidence) |
|---|---|---|
| 2–7 | `inventories/staging/hosts.yml`, `group_vars/web.yml`, `host_vars/stage-web-02.yml` | Separate environment and role groups; port override 8081 only on second host |
| 8–13 | `site.yml`, `roles/web_service/tasks/main.yml`, handlers | First converge may change; second unchanged run has zero configuration changes and no reload |
| 14–19 | `roles/web_service/templates/nginx.conf.j2`, `tasks/validate.yml` | Ports 8080/8081, 2m limit; malformed variables rejected; candidate validated by remote Nginx before replacement |
| 20–25 | `roles/web_service/{defaults,tasks,templates,handlers,meta}` | Self-contained built-in-only role; inventory overrides defaults |
| 26–31 | Original Vault/access resources | Synthetic-only secrets; synthetic Vault CLI round-trip; SSH trust and task-level output protection untested |
| 32–37 | `tests/test_fixtures.py`, `verify.yml` | Syntax, precedence, render, guard and mutation tests; verify checks live checksum/health without reconciling |
| 38–43 | `rollout.yml`, `roles/web_service/tasks/rollout.yml` | Sorted serial-one batches; failed canary restored, verified, then explicitly fails to stop progression |
| 44–49 | `EXERCISES.md`, `OPERATIONS.md` | Change/evidence/recovery handover with actual observations left unclaimed |

## Execution semantics (for the future approved disposable lab only)

- `site.yml` converges a known-good 200 configuration, flushes a change-notified
  reload and checks HTTP status plus the host marker before the next batch.
- `verify.yml` reads service state, compares SHA256 of live bytes against the
  rendered template, runs `nginx -t`, and requests the local endpoint. It never
  corrects drift. Template defaults remain role defaults, not play vars, so
  inventory overrides win.
- `rollout.yml` first verifies a known-good baseline and captures its exact bytes
  in memory on each host. Only then can it deploy a candidate. With
  `-e inject_unready_canary=true`, the first host gets valid syntax but HTTP 503.
  Rescue restores captured bytes, reloads, verifies, and explicitly fails even
  after recovery; later batches must not run. Unexpected rescue failure is
  also a stop, never authorization to advance. This is not a multi-file or
  database rollback mechanism.
- `--check` is a prediction, not health evidence. On a fresh target package
  installation is only predicted; unavailable config/service preview is
  skipped with an explanation. The rollout rehearsal is skipped in check mode.
- `--diff` is permitted here only for this public config. Do not copy this
  setting into a secret-bearing task; use `no_log: true` and `diff: false` there.

## What the local tests do NOT establish

No fleet execution, apt/package outcome, privilege success, Nginx validation,
HTTP response, rescue behavior under Ansible execution, unchanged-run recap,
Vault task execution, or full ansible-lint run is claimed. Jinja rendering and static
ordering checks are not a service emulator. Missing var files in original
lesson syntax tests are replaced **only in a temporary syntax-check copy** by
public synthetic strings; this is not a Vault task test. Separately, the Vault
CLI encrypts and reads a synthetic payload in a unique temporary directory with
a newly generated password. Neither password nor plaintext output is logged or
committed. Real secret exercises need separate access approval and review. Original `setup.sh` lesson 37 and local
lesson 28 playbook modify local paths: do not run them on this host.

Preserve original handouts as source records. Parent delivery must synchronize
repaired raw `.yml`/`.sh` downloads and publish any successor archive separately;
this local Git commit does neither. No remote push is part of this package.
