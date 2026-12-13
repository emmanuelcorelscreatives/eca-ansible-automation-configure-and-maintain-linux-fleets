Ansible Automation: Configure and Maintain Linux Fleets — Lesson 21: Dependencies
Resource: ENVIRONMENT.md
Purpose: Provides a reusable environment record and installation sequence for the example web role.

# Control-node environment

Combination to check: Python 3.12 and ansible-core 2.21.6.

Repository modules: ansible.builtin.package, ansible.builtin.template, and ansible.builtin.service. They are supplied by ansible-core.
External collections required: none.
Downloaded roles required: none. The web role is part of this repository.

From the repository root on a Linux control node with Python 3.12 available:

```sh
python3.12 --version
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-control.txt
python --version
ansible --version
ansible-playbook --syntax-check -i inventory/staging/hosts.yml site.yml
```

Add `.venv/` to `.gitignore`. Use the repository's actual inventory and playbook paths if they differ from this example. Record the Python version, ansible-core version, and successful repository check as tested only after observing those results locally. A syntax check does not verify managed-host configuration or service health.

If the repository begins using an external collection, list its required, tested version in `requirements.yml` and add `ansible-galaxy collection install -r requirements.yml` to the setup sequence. Update this record when the pinned tool version or the repository's real dependencies change.


Verified course plan date: 2026-11-04