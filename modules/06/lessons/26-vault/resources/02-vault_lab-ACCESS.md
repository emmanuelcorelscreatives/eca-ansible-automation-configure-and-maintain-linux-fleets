Ansible Automation: Configure and Maintain Linux Fleets — Lesson 26: Vault
Resource: vault_lab/ACCESS.md
Purpose: Repository-safe record of which people or jobs need decryption access and how to run the local check.

Encrypted input: vault_lab/secret.yml
Vault identity: lab

Human access: An authorized control-node operator obtains the vault password from an approved private source and enters it at the prompt.
Automation access: A designated job needs a protected password source at run time if it loads this file.
Managed hosts: No vault password is needed on a managed host for this localhost check.

Check: ansible-playbook -i localhost, -c local vault_lab/check.yml --vault-id lab@prompt

Do not commit the vault password, a plaintext password file, or a decrypted copy.


Verified course plan date: 2026-11-04