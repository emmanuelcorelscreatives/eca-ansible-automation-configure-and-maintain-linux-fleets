# 26. Vault

[Course index](../../../../README.md)

## Learning objective

Encrypt a test secret and document who or what needs access to decrypt it.

## Materials

- [vault_lab/check.yml](resources/01-vault_lab-check.yml) — Local playbook that confirms an authorized run can load the encrypted test variable without displaying its value.
- [vault_lab/ACCESS.md](resources/02-vault_lab-ACCESS.md) — Repository-safe record of which people or jobs need decryption access and how to run the local check.
- [Vault lab commands](resources/03-Vault-lab-commands.txt) — Copyable command sequence for creating the encrypted test input and checking authorized loading.

## Check your understanding

The test secret is encrypted, and its decryption requirement is known.

## Next lesson

Next, restrict privileged execution to the work that needs it.
