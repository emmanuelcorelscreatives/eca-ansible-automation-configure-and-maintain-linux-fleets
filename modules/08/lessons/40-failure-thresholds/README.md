# 40. Failure thresholds

[Course index](../../../../README.md)

## Learning objective

Select and test a failure setting that stops the two-host rollout before an unsafe next batch.

## Materials

- [threshold-lab.ini](resources/01-threshold-lab.ini.txt) — Two logical hosts for a local, non-changing batch test.
- [threshold-lab.yml](resources/02-threshold-lab.yml) — Complete test playbook; begin with a threshold of 50, then change only that value to 0 and rerun.
- [Failure-boundary test](resources/03-Failure-boundary-test.txt) — Record the selected hosts and whether the peer entered either test run.

## Check your understanding

You can explain when the rollout stops and why.

## Next lesson

Next, restore a known-good configuration after a failure.
