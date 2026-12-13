# 42. Guided build: Controlled rollout and recovery

[Course index](../../../../README.md)

## Learning objective

Deploy a deliberately broken configuration to a canary, stop propagation, and verify recovery.

## Materials

- [Disposable two-host inventory](resources/01-Disposable-two-host-inventory.txt) — Provide an explicit two-host rollout target; replace both addresses with those of disposable Ubuntu hosts before running anything.
- [Controlled Nginx health fixture](resources/02-Controlled-Nginx-health-fixture.txt) — Supply the same template for baseline, deliberate failure, and recovery.
- [Serial rollout playbook](resources/03-Serial-rollout-playbook.txt) — Apply one host at a time and require a successful endpoint check before advancing.
- [Read-only host observation](resources/04-Read-only-host-observation.txt) — Measure endpoint status and configuration-file content without treating the deliberate 503 as an observation-playbook failure.
- [Run and evidence commands](resources/05-Run-and-evidence-commands.txt) — Provide the exact baseline, controlled failure, independent observations, and limited recovery sequence for a Bash control-node terminal.
- [Rollout decision record](resources/06-Rollout-decision-record.txt) — Preserve the failure input, observed stop, later-host comparison, recovery action, and final checks.

## Check your understanding

You have demonstrated a contained failed rollout and a checked recovery.

## Next lesson

Next, test whether the safeguards still work when a failure detail changes.
