# 38. Serial batches

[Course index](../../../../README.md)

## Learning objective

Configure a rollout that changes only a limited number of fleet hosts at a time.

## Materials

- [rollout-serial.yml](resources/01-rollout-serial.yml) — A harmless two-host play for observing Ansible batch size and order. The serial, ordering, batch-variable, and copy behavior follows the official Ansible documentation. ([docs.ansible.com](https://docs.ansible.com/projects/ansible/latest/playbooks_strategies.html?utm_source=openai))
- [Serial rollout run sheet](resources/02-Serial-rollout-run-sheet.txt) — Commands and observation points for the two-host demonstration. The host-list option and serial execution are documented by Ansible. ([docs.ansible.com](https://docs.ansible.com/projects/ansible/latest/cli/ansible-playbook.html?utm_source=openai))

## Check your understanding

A change can reach one host before it reaches the rest of the fleet.

## Next lesson

Next, decide whether that first batch is healthy enough to continue.
