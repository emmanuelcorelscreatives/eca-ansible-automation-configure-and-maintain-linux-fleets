# 4. Connection variables

[Course index](../../../../README.md)

## Learning objective

Set connection identities and privilege-escalation requirements without embedding secrets.

## Materials

- [inventory/staging.yml](resources/01-inventory-staging.yml) — Example two-host inventory with per-host connection identities and shared escalation settings. Replace the documentation addresses and example account names with your lab values. ([docs.ansible.com](https://docs.ansible.com/projects/ansible/latest/inventory_guide/intro_inventory.html?utm_source=openai))
- [inventory/ACCESS.txt](resources/02-inventory-ACCESS.txt) — Companion record of access prerequisites and the privilege boundary; it contains no credentials. The inventory inspection commands display configured host values without executing on the hosts. ([docs.ansible.com](https://docs.ansible.com/projects/ansible/latest/user_guide/connection_details.html?utm_source=openai))

## Check your understanding

Each host has an identifiable connection identity and privilege boundary.

## Next lesson

Next, test that access with discovery commands that do not change hosts.
