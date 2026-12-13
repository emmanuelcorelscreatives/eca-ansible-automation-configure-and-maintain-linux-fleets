# Disposable fleet handover runbook

Scope: only the two approved disposable staging Ubuntu VMs. Production inventory
is offline comparison data. Operator, backup and approver: to be assigned by the
lab owner before any execution. This is not a production operations approval.

1. Verify Git revision, reviewed change and private environment. Inspect explicit
   inventory and list-hosts; compare names and addresses with the approved VMs.
2. Read `README.md` and `EXERCISES.md`. Record actual controller/target versions.
   Static review baseline is ansible-core 2.19.15, not a claim about a fleet.
3. Use `site.yml` for initial baseline and drift reconciliation, `verify.yml`
   for independent read-only checks, and `rollout.yml` only for the documented
   canary rehearsal. Never use a baseline apply to conceal an unreviewed failure.
4. Stop on any failed gate. Rollout rescue is exact single-file rollback from
   an in-memory verified baseline, followed by health and checksum checks. If
   connection, service or rescue fails, escalate to the lab owner and inspect
   the VM console; do not disable assertions or enlarge the target set.
5. Record a known-good Git commit only after actual verification. No known-good
   fleet commit is established by this static test batch. For recovery after a
   controller interruption, inspect current VM state and select the previously
   verified revision in a separate checkout with the same explicit inventory;
   obtain a fresh affected-host approval before applying it. A Git reset alone
   does not recover the fleet, package state or data.
6. Preserve private execution logs, selected hosts, exit codes, first/second run
   recaps, independent health, checksum and rollback comparisons. Have a backup
   operator review them before marking the lab ready. Never attach credentials,
   Vault passwords or decrypted content to the evidence pack.

Access: normal SSH host-key verification; keys and sudo secrets outside Git.
No production credential is used. Vault and output-protection lessons require
separate synthetic secrets and their own disposable execution evidence; the web
role intentionally has no application secret dependency.

Current readiness: offline syntax/static evidence only. Full VM acceptance,
Vault task behavior, idempotence and recovery execution remain pending. Parent alone
handles archive synchronization/delivery; no publish, binding or media work is
performed by this owner.
