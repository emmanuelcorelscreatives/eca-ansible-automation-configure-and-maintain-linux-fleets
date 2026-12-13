# 43. Challenge and review: Controlled rollout and recovery

[Course index](../../../../README.md)

## Learning objective

Diagnose a changed canary-failure case and prove it does not spread across the fleet.

## Materials

- [Controlled canary challenge files](resources/01-Controlled-canary-challenge-files.txt) — Complete exercise files for two disposable, systemd-based NGINX staging hosts named web1 and web2. Place the files under exercise/ in a repository whose inventory/staging/hosts.yml has a web group containing those hosts. Confirm that port 8088 is free on both hosts before preparation.
- [Canary run and evidence commands](resources/02-Canary-run-and-evidence-commands.txt) — Run the corrected exercise in order and retain the actual rollout and final verification records.

## Check your understanding

You can show why the failure stayed contained and how service health was restored.

## Next lesson

Next, use the repository to configure fresh disposable hosts.
