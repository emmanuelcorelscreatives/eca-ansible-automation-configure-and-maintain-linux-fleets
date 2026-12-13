# 34. Assertions

[Course index](../../../../README.md)

## Learning objective

Verify the resulting package, service, and configuration states with explicit checks.

## Materials

- [verify.yml](resources/01-verify.yml) — Read-only example using documented package facts, service facts, assertions, file inspection, and a local web request. ([docs.ansible.com](https://docs.ansible.com/projects/ansible/latest/collections/ansible/builtin/package_facts_module.html?utm_source=openai))
- [verification commands](resources/02-verification-commands.txt) — Run the normal check, test an incorrect expectation without changing a host, then restore the normal expectation. The example site path and document root follow Ubuntu’s single-site Nginx layout. ([ubuntu.com](https://ubuntu.com/server/docs/how-to/web-services/configure-nginx/))

## Check your understanding

Your checks can test outcomes instead of relying on a successful playbook exit alone.

## Next lesson

Next, compare an actual host change with the declared state.
