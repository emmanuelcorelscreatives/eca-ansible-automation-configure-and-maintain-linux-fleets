# CR-045: reject an unsafe candidate before rollout

**Offline route for lessons 32–37 and 45–46.** A request authorizes one change:
raise the request-body limit from `2m` to `4m` on both staging aliases. Preserve
the per-host ports, HTTP 200 setting and byte-identical rendered production
comparison configs. Production here is synthetic data, never a destination.

Use Python and Jinja2 from the existing lab test environment. No install is
needed if that environment is available. Work from `lab/`. The checker reads
only the two named synthetic JSON fixtures and the committed Jinja template,
renders in memory, and does not invoke Ansible, Nginx, SSH or the network. Do not
supply exported credentials, real inventory or untrusted templates.

## Tasks

1. Inspect `inputs/baseline.json`. Predict which four aliases must appear and
   explain why `stage-web-02` must keep port `8081` even though the other port
   values are `8080`. Compare with `../inventories/staging/host_vars/stage-web-02.yml`
   (relative to this README) and the two inventory group-var files.
2. Before running, classify each supplied candidate: approved scope, incomplete
   rollout, out-of-scope environment change, or lost host override. Run each
   with the command below, replacing `candidate-good` with the fixture name.
   Capture the exit status immediately; save stdout and stderr separately if
   collecting evidence. A refusal must produce no success report.
3. Compare the accepted report with `expected-good.json`. Check which hashes
   match and which differ. A changed hash alone is not enough: explain how the
   checker constrains the rendered change to exactly one directive.
4. In a scratch copy of `candidate-good.json`, remove `stage-web-02`. Predict the
   result and run the same checker against that scratch file. Then restore the
   row and try a string `"8081"` instead of integer `8081`. Explain why guessing
   or silently coercing values is unsafe in this preflight.

From `lab/`, with the existing lab environment active:

```sh
python preflight/review_candidate.py preflight/inputs/baseline.json preflight/inputs/candidate-good.json
printf 'exit=%s\n' "$?"
```

## Expected outputs and worked solution

| Candidate | Exit | Expected output |
|---|---:|---|
| `candidate-good.json` | 0 | Stdout equals `expected-good.json`; `PASS_OFFLINE_ONLY` |
| `candidate-partial.json` | 2 | Stderr `REFUSED STAGING_CHANGE_INCOMPLETE`; stdout empty |
| `candidate-production-spill.json` | 2 | Stderr `REFUSED PRODUCTION_CHANGED`; stdout empty |
| `candidate-wrong-port.json` | 2 | Stderr `REFUSED HOST_INVARIANTS`; stdout empty |
| Scratch: missing alias | 2 | Stderr `REFUSED HOST_SCOPE`; stdout empty |
| Scratch: string port | 2 | Stderr `REFUSED HOST_INVARIANTS`; stdout empty |

The good candidate changes only the two staging size fields. Both staging hashes
change; both production before/after pairs match. Preserve the `stage-web-02`
host override at integer `8081`, not `8080` and not a string. Compare full
rendered bytes after replacing the one expected directive; this detects a
second changed line even if it is just a comment. Reject unknown or missing
fields, duplicate keys, unexpected hosts, no-ops and partial changes instead of
skipping them. Repair the input and rerun; do not waive a refusal. The baseline
fixture is checked against resolved static inventory and role defaults in the
existing offline suite.

Evidence to retain: candidate filename, exit status, refusal or report, and the
reviewer's decision. `PASS_OFFLINE_ONLY` is neither deployment authorization nor
proof of Nginx syntax, actual environment state, Ansible runtime validation,
health, idempotence or recovery. Finish this route without executing a playbook,
including `--check`.
