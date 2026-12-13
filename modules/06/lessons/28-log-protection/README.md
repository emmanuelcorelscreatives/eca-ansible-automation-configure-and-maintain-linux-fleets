# 28. Log protection

[Course index](../../../../README.md)

## Learning objective

Prevent the test secret from appearing in task output and diffs.

## Materials

- [log-protection.yml](resources/01-log-protection.yml) — Complete localhost playbook for the demonstration; uses an existing encrypted test variable without including its value.
- [Local demonstration commands](resources/02-Local-demonstration-commands.txt) — Prepare a public-only comparison and run the protected playbook without putting the Vault password or test secret in a command.

## Check your understanding

You can protect a secret during execution as well as at rest.

## Next lesson

Next, verify the identity of the hosts receiving those operations.
