# 35. Drift comparison

[Course index](../../../../README.md)

## Learning objective

Detect a harmless manual configuration change and reconcile it with the declared state.

## Materials

- [drift-compare.yml](resources/01-drift-compare.yml) — Practice playbook that declares the content and metadata of the harmless lab configuration fragment.
- [files/drift-lab.conf](resources/02-files-drift-lab.conf.txt) — Declared, comment-only content for the disposable-host exercise.
- [Drift comparison commands](resources/03-Drift-comparison-commands.txt) — Run the targeted baseline, introduce one manual edit, preview reconciliation, apply it, and check the resulting file.

## Check your understanding

You can distinguish manual drift from the declared configuration and restore that configuration.

## Next lesson

Next, capture the full drift-and-reconciliation workflow.
