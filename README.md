# Ansible Automation: Configure and Maintain Linux Fleets

Emmanuel Corels Academy

Over 12 hours and 49 practical lectures, you will build one coherent Ansible project for a small web-server fleet. Starting with inventory and safe discovery, you will develop idempotent playbooks, parameterized configuration, reusable roles, protected secrets, drift checks, and a controlled rollout with recovery. Each stage includes a guided build and a challenge that helps you test the result rather than simply watch it work. You will need command-line familiarity, SSH access, YAML basics, and experience with Linux services. Labs use one control node and at least two disposable Linux targets with approved access. The course focuses on configuration management; Linux fundamentals and cloud provisioning are not taught. Independent practice is additional to the 12 hours of video. The teaching environment will use a tested, documented tool and version combination; any supplied simulation will be identified as a simulation, not presented as evidence of a live deployment.

## Using these materials

Work through the modules in order. Each lesson page identifies its objective and supplied resources. Read setup instructions in each resource before running commands; examples can be lesson-specific rather than parts of one runnable application. Use an isolated practice environment and synthetic data, not production credentials or systems. Cloud and hosted-service exercises may incur charges; review prerequisites and cleanup instructions first.

Expected results in exercises are expectations, not a claim that a test was executed on your machine. Retain your observations and compare them with the stated checks.

## Acquire the complete materials on Ubuntu

Use the course's supplied **complete repository ZIP** or its published Git
repository link. An individual lesson download is not the repository. Do not
invent a repository URL or use a private maintenance path. If the course does
not supply a complete archive or Git link, ask the instructor for it before
continuing.

- **ZIP:** download the complete archive from the course, open it in Ubuntu
  Archive Manager, and extract it into a new directory you own. Do not merge
  it over an existing working copy. Open the extracted top-level folder (some
  archives add one enclosing folder). It must contain this `README.md`,
  `modules/` and `lab/`; `lab/requirements-test.txt` must be present. In Files,
  use **Open in Terminal** in that top-level folder. No Git installation is
  required for this route. Compare the archive checksum if the course supplies
  one; stop if it differs.
- **Git:** Git must already be installed, or an authorized lab administrator
  must provide it (`sudo apt install git` on Ubuntu). Copy the published course
  repository URL into `COURSE_REPOSITORY_URL` below; the command refuses an
  empty value. Use a new destination; do not clone over another project.

  ```sh
  : "${COURSE_REPOSITORY_URL:?Set this to the published course repository URL}"
  git clone -- "$COURSE_REPOSITORY_URL" ansible-course
  cd ansible-course
  git status --short
  git rev-parse HEAD
  ```

  If a course release/tag is specified, check out that supplied release before
  proceeding and record the resulting commit. A ZIP may have no `.git/`;
  record the archive name/checksum instead of running Git commands there.

Both routes end at the same repository root. Follow
[Ubuntu Python prerequisites and lab setup](lab/README.md#safety-and-setup)
before creating any virtual environment, including the separate lesson 21
control-node environment. The lesson 21 resource and version pin are unchanged;
this prerequisite applies to its `python3.12 -m venv` step as well.
These are learner setup instructions,
not permission to install packages on a shared teaching or production host.

## Coherent practice successor

See [lab/README.md](lab/README.md) for a complete inventory, role, playbooks,
offline tests and exercise/solution checks. It is opt-in and does not imply a
verified live deployment. Earlier lesson resources keep their lesson-specific
paths and aliases; do not merge them blindly into the successor.

## Curriculum

### 1. Opening orientation

- [1. Course Introduction and Landing-Page Video](modules/01/lessons/01-course-introduction-and-landing-page-video/README.md)

### 2. Stage 1: Inventory and execution model

- [2. Control and managed nodes](modules/02/lessons/02-control-and-managed-nodes/README.md)
- [3. Inventory groups](modules/02/lessons/03-inventory-groups/README.md)
- [4. Connection variables](modules/02/lessons/04-connection-variables/README.md)
- [5. Ad hoc checks](modules/02/lessons/05-ad-hoc-checks/README.md)
- [6. Guided build: Inventory and execution model](modules/02/lessons/06-guided-build-inventory-and-execution-model/README.md)
- [7. Challenge and review: Inventory and execution model](modules/02/lessons/07-challenge-and-review-inventory-and-execution-model/README.md)

### 3. Stage 2: Playbooks and idempotency

- [8. Modules](modules/03/lessons/08-modules/README.md)
- [9. Tasks and handlers](modules/03/lessons/09-tasks-and-handlers/README.md)
- [10. Conditionals and loops](modules/03/lessons/10-conditionals-and-loops/README.md)
- [11. Idempotence](modules/03/lessons/11-idempotence/README.md)
- [12. Guided build: Playbooks and idempotency](modules/03/lessons/12-guided-build-playbooks-and-idempotency/README.md)
- [13. Challenge and review: Playbooks and idempotency](modules/03/lessons/13-challenge-and-review-playbooks-and-idempotency/README.md)

### 4. Stage 3: Variables and templates

- [14. Precedence](modules/04/lessons/14-precedence/README.md)
- [15. Group and host values](modules/04/lessons/15-group-and-host-values/README.md)
- [16. Templates](modules/04/lessons/16-templates/README.md)
- [17. Validation](modules/04/lessons/17-validation/README.md)
- [18. Guided build: Variables and templates](modules/04/lessons/18-guided-build-variables-and-templates/README.md)
- [19. Challenge and review: Variables and templates](modules/04/lessons/19-challenge-and-review-variables-and-templates/README.md)

### 5. Stage 4: Roles and reusable structure

- [20. Role anatomy](modules/05/lessons/20-role-anatomy/README.md)
- [21. Dependencies](modules/05/lessons/21-dependencies/README.md)
- [22. Tags and limits](modules/05/lessons/22-tags-and-limits/README.md)
- [23. Environment separation](modules/05/lessons/23-environment-separation/README.md)
- [24. Guided build: Roles and reusable structure](modules/05/lessons/24-guided-build-roles-and-reusable-structure/README.md)
- [25. Challenge and review: Roles and reusable structure](modules/05/lessons/25-challenge-and-review-roles-and-reusable-structure/README.md)

### 6. Stage 5: Secrets and safe access

- [26. Vault](modules/06/lessons/26-vault/README.md)
- [27. Privilege](modules/06/lessons/27-privilege/README.md)
- [28. Log protection](modules/06/lessons/28-log-protection/README.md)
- [29. SSH trust](modules/06/lessons/29-ssh-trust/README.md)
- [30. Guided build: Secrets and safe access](modules/06/lessons/30-guided-build-secrets-and-safe-access/README.md)
- [31. Challenge and review: Secrets and safe access](modules/06/lessons/31-challenge-and-review-secrets-and-safe-access/README.md)

### 7. Stage 6: Testing and drift

- [32. Syntax and lint](modules/07/lessons/32-syntax-and-lint/README.md)
- [33. Check and diff modes](modules/07/lessons/33-check-and-diff-modes/README.md)
- [34. Assertions](modules/07/lessons/34-assertions/README.md)
- [35. Drift comparison](modules/07/lessons/35-drift-comparison/README.md)
- [36. Guided build: Testing and drift](modules/07/lessons/36-guided-build-testing-and-drift/README.md)
- [37. Challenge and review: Testing and drift](modules/07/lessons/37-challenge-and-review-testing-and-drift/README.md)

### 8. Stage 7: Controlled rollout and recovery

- [38. Serial batches](modules/08/lessons/38-serial-batches/README.md)
- [39. Health gates](modules/08/lessons/39-health-gates/README.md)
- [40. Failure thresholds](modules/08/lessons/40-failure-thresholds/README.md)
- [41. Recovery](modules/08/lessons/41-recovery/README.md)
- [42. Guided build: Controlled rollout and recovery](modules/08/lessons/42-guided-build-controlled-rollout-and-recovery/README.md)
- [43. Challenge and review: Controlled rollout and recovery](modules/08/lessons/43-challenge-and-review-controlled-rollout-and-recovery/README.md)

### 9. Stage 8: Capstone fleet handover

- [44. Clean run](modules/09/lessons/44-clean-run/README.md)
- [45. Change request](modules/09/lessons/45-change-request/README.md)
- [46. Evidence](modules/09/lessons/46-evidence/README.md)
- [47. Operations guide](modules/09/lessons/47-operations-guide/README.md)
- [48. Guided build: Capstone fleet handover](modules/09/lessons/48-guided-build-capstone-fleet-handover/README.md)
- [49. Challenge and review: Capstone fleet handover](modules/09/lessons/49-challenge-and-review-capstone-fleet-handover/README.md)
