# 13. Challenge and review: Playbooks and idempotency

[Course index](../../../../README.md)

## Learning objective

Correct a repeated-change or restart defect and demonstrate a clean second unchanged run.

## Materials

- [web.yml — defective starting playbook](resources/01-web.yml-defective-starting-playbook.txt) — A runnable two-host web-service playbook with a repeated-write defect for the diagnosis exercise.
- [files/fleet.conf](resources/02-files-fleet.conf.txt) — The fixed playbook's local source file for the intended nginx configuration.
- [web-fixed.yml — worked repair](resources/03-web-fixed.yml-worked-repair.txt) — Complete repaired version to compare with the learner's edit to web.yml.
- [run-record.txt](resources/04-run-record.txt) — Blank record for the learner's observed defect, repair, and per-host unchanged-run evidence.

## Check your understanding

You have evidence that the declared service state stays stable across unchanged runs.

## Next lesson

Next, trace which variable value Ansible actually uses.
