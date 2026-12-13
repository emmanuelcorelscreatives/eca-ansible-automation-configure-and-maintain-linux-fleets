# 11. Idempotence

[Course index](../../../../README.md)

## Learning objective

Interpret changed status and verify that a second unchanged playbook run makes no unnecessary changes or restarts.

## Materials

- [idempotence.yml](resources/01-idempotence.yml) — Complete focused playbook for testing stable file and service state across two consecutive runs.
- [idempotence-test-commands](resources/02-idempotence-test-commands.txt) — Commands for performing the unchanged two-run idempotence test.
- [repeated-restart-defect](resources/03-repeated-restart-defect.txt) — Temporary defect snippet used to recognize a service action that reports change and restarts on every run.
- [idempotence-review-checklist](resources/04-idempotence-review-checklist.txt) — Short procedure for diagnosing a nonzero changed count on an unchanged second run.

## Check your understanding

You can use a second run to test whether the playbook needlessly changes or restarts anything.

## Next lesson

Next, build the complete web-service playbook.
