# Exercise and worked checks

Run offline tests first; all live steps below are **unexecuted**, conditional on
an independently approved disposable lab. Use only `inventories/disposable/hosts.yml`.
Do not execute the original production worksheets literally against a fleet.

## A. Inventory and variable precedence (offline)

Inspect both explicit inventories using `ansible-inventory --list` (no network).
Predict ports for both staging aliases, then compare actual hostvars. Change
only a temporary copy of staging group vars to `web_client_max_body_size: 4m`.
Explain why production remains 2m and why the host override keeps port 8081.
Worked answer: staging group vars override role defaults; the second host's port
wins over group vars. Production has a separate group_vars directory. The test
suite confirms checked-in hostvars and template substitutions, not a live change.

## B. Idempotence and drift (approved VMs only)

1. Record revision, tools, exact inventory path and list-hosts output.
2. Apply `site.yml` once, then apply again without changing inputs. Capture both
   exit codes/recaps and handler output. Second run should change no files and
   should not reload. Investigate rather than normalize unexpected changes.
3. Run `verify.yml`; require checksum, Nginx syntax, service and HTTP checks.
4. On just one disposable target add a harmless comment to
   `/etc/nginx/nginx.conf` using the VM console. Do not touch service directives.
5. Run `verify.yml` for that alias; expect checksum rejection even if health
   remains 200. Preserve the observed failure before reconciling.
6. Preview `site.yml --check --diff` for that alias, apply only that alias and
   repeat verification and unchanged apply. Never treat preview as a repair.

## C. Environment-specific request (CR-045 successor)

For a complete route without VMs, use [fail-closed candidate validation](preflight/README.md).
The steps below are the separate, unexecuted disposable-VM route.

Edit `inventories/disposable/group_vars/web.yml` from 2m to 4m. This coherent
successor manages `/etc/nginx/nginx.conf`, **not** `conf.d/site.conf`, and probes
`http://127.0.0.1:<resolved-port>/healthz`, **not** port 80. Review the diff;
preview only the two disposable hosts; apply and run `verify.yml`. Read back the
`client_max_body_size 4m;` directive through authorized target observation;
repeat apply and require no config changes. Production comparison inventory
must remain 2m; do not connect to it. Revert to 2m and reverify before D.

## D. Canary failure and recovery

1. Establish and verify the 2m baseline with `site.yml` and `verify.yml` on both
   disposable hosts. Retain both SHA256 checksums and status results.
2. Apply `rollout.yml -e inject_unready_canary=true` to the explicit disposable
   inventory. Expected nonzero exit is **intentional**, not a pass by itself.
3. Require evidence of stage-web-01's 503 gate, restoration, reload, exact-byte
   and HTTP recovery verification and explicit final stop. No deployment task
   should execute on stage-web-02. If recovery fails, keep stopped.
4. Run independent `verify.yml` on both hosts and compare both checksums to
   baseline. A healthy canary alone does not prove the later host was untouched.
5. Run a no-injection rehearsal only after reviewing the failure record.

## Evidence record to complete after actual execution

| Field | Observation |
|---|---|
| Approved disposable inventory / actual selected hosts | Not executed |
| Revision / control and target versions / approver | Not executed |
| First apply and second apply exit/recaps, reload count | Not executed |
| Drift negative result / repaired result | Not executed |
| CR-045 before, after, revert, production-file hash | Not executed |
| Canary failed task / rescue / stop / command exit | Not executed |
| Each host before and after checksum / health | Not executed |
| Outstanding issue / reviewer / decision | Pending disposable execution |

Keep raw logs private until checked for addresses, identity and secrets. Never
replace these fields with predicted success or mark local static tests as fleet
readiness. Clean up only the two authorized disposable VMs through their normal
lab lifecycle; this package has no host/fleet cleanup automation.
