#!/usr/bin/env bash
set -euo pipefail
umask 077
mkdir -- drift-lab # refuse to overwrite a previous sample
mkdir -- drift-lab/templates drift-lab/evidence
cat > drift-lab/inventory.yml <<'EOF'
all:
  children:
    web:
      hosts:
        web01:
          ansible_connection: local
EOF
cat > drift-lab/site.yml <<'EOF'
---
- name: Review drift on one local sample
  hosts: web
  gather_facts: false
  tasks:
    - name: Ensure sample destination exists
      ansible.builtin.file:
        path: "{{ playbook_dir }}/sample"
        state: directory
        mode: '0755'
    - name: Render sample web configuration
      ansible.builtin.template:
        src: templates/site.conf.j2
        dest: "{{ playbook_dir }}/sample/site.conf"
        mode: '0644'
EOF
cat > drift-lab/templates/site.conf.j2 <<'EOF'
server {
    listen 8080;
}
EOF
# Run with: bash setup.sh
# Then: cd drift-lab
# Read the worksheet before use. This legacy example is for an approved
# disposable VM only; it uses a local connection inside that VM and does
# not manage any active service. Do not execute on the host.

# Verified course plan date: 2026-11-04
