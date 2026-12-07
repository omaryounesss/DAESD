# F1 to F2 catalogue integration

Current evidence update, 24 November: the catalogue now contains F1-published products. Live F2 update `omar-update-003` completed at quantity 40 and order `omar-order-008` completed at quantity 37 for the same product; Operate and SQLite agree. See [completion review](task1-completion-review-2026-11-24.md). The original installation/verification limitations below describe the earlier installation session, not a claim that integration is still undeployed.

F1's existing "Publish product listing" task is now a service task with job type
f1-publish-product. The inventory worker handles it using the same SQLite database
as F2. It commits the product, traceability, season schedule and cached job result
in one transaction before completing the job. F1 then notifies the producer.

The existing operational diagrams and F2 routes are unchanged. F1 forms, certification
and manual-review routes are preserved. A failed database write prevents F1 from
reporting successful publication. Retry does not reset stock already changed by F2.
A different listing cannot replace an existing product with the same ID.

## Deployment and execution

From the repository root, deploy F1 with `python scripts/deploy_f1.py` and the complete checkout/inventory bundle with `python scripts/deploy_ordering.py`. Follow the [F2 runbook](../../camunda/f2/README.md) for existing-cluster subscription checks and worker startup. The Java certification service must run for organic certification requests.

Start a new F1 instance and submit a valid listing. Publication produces `productId` and `cataloguePersisted=true`; the product then appears in the native F2 stock-update form. By default the product ID is the generated listing ID. Existing process instances retain their deployed version.

## Verification

Python integration tests cover publication, database reopen, F2 validation,
stock update and purchase, duplicate delivery, collision rejection and invalid
publication rollback. The existing F2 test suite is also run.
The F1 embedded engine route tests use a simulated publication worker; actual
SQLite effects are tested by Python. Live cluster verification is separate.

## Current limitation

This is a local demo catalogue: keep one shared worker running against the same
database. It is not a centrally hosted catalogue service.

Historical local checks on 24 November recorded 32 Python passes; embedded route execution was blocked by loopback permissions during that session. Native F1/F2 integration evidence is recorded in the completion review above. The [7 December checkout rehearsal](../evidence/2026-12-07-f2-checkout.json) separately records successful, declined, insufficient-stock and last-item scenarios.
