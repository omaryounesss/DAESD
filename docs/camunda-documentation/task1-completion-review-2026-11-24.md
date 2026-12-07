# F1/F2 integration test record — 24 November 2026

Historical evidence from the earlier inventory implementation. Later native Tasklist, seasonal-message, notification and checkout results are recorded in the [F2 live validation](f2-tasklist-live-validation-2026-11-24.md) and [December checkout evidence](../evidence/2026-12-07-f2-checkout.json).

## Verified integration

Existing runs were inspected in the signed-in UWE Frenchay 2026 Operate UI and compared with the current SQLite catalogue. They were not newly submitted during this review.

| Evidence | Result |
| --- | --- |
| Product `LST-20261124124331893` | Stored with matching listingId, publication timestamp and traceabilityRecord |
| F2 instance `4503599682343002`, update `omar-update-003` | Completed 24 November 13:36:20; validated and saved quantity 40, revision 3, in season and available |
| F2 instance `4503599682344882`, order `omar-order-008` | Completed 24 November 13:40:27; purchasedQuantity 3, quantity 37, revision 4, available |
| SQLite orders and cached jobs | Same order/product/quantity; current product quantity 37, revision 4 |
| Earlier product `LST-20261124112311151` | Low-stock notification recorded at quantity 1; out-of-stock notification recorded at zero |
| Python verification | 32 tests passed on 24 November; temporary/in-memory databases, no live catalogue reset |
| Camunda F2 parser/schema check | `mvn -o -Dtest=ModelValidationTest test` passed on 24 November; one test, zero failures/errors. This validates deployment files, not timed execution |
| Embedded F2 route/timeout rerun | `mvn -o -Dtest=InventoryProcessTest test` failed before process execution on 24 November: all three tests reported engine startup errors caused by `Unable to establish loopback connection` / `Permission denied: connect`. No route/timeout assertion was established |
| Form references | All seven linked formIds resolve to included form files; the additional F2 correction form is standalone and is not a Tasklist task |

These records establish F1 persistence and F2 inventory updates on the tested versions. Later certification runs are recorded in the [final integration check](task1-final-live-check-2026-11-24.md).

## Exceptions and honest limits

| Case | Evidence/status | Qualification at time of test |
| --- | --- | --- |
| Invalid update, correction and administrator rejection/approval | Nine previous live scenarios documented in `f2-live-validation-2026-11-23.md` | The approval test was seeded at counter 2; it did not repeat all three attempts. |
| Empty productId | Instance `4503599682333827` reached a no-retries-left incident at stock reduction; variables were productId `""`, orderId `LST-20261124124331893`, purchasedQuantity 3 | Invalid demonstration input; no valid product identifier was supplied. |
| Overselling | Worker raises `Insufficient stock; no negative quantity is permitted`; Python rollback test passes; two live dashboard incidents carry this message | An incident rather than a low-stock or out-of-stock notification. |
| Duplicate order / repeated job | Python tests verify no repeated deduction and reject conflicting order reuse | Still requires a recorded live duplicate-message/recovery demonstration |
| Dynamic seasonal scheduling | Python tests cover date replacement, independent products, zero stock, stale actions and restart recovery | Service-side scheduler updates SQLite; it does not invoke Camunda seasonal routes |
| Seasonal BPMN starts | Fixed dates in executable file: 2026-11-01 and 2027-01-01; single demo product configured by F2_TIMER_PRODUCT_ID | Historical fixed-date configuration; replaced by the per-product message scheduler. |
| Review timeout | PT48H is configured; existing Java test advances engine clock by 49 hours | No successful engine or live timeout execution was established in this check. |
| Notifications | SQLite demo records only; outbox has no delivery loop | No delivery to an external receiver established in this run. |
| Payments | `f2-order-paid` is an integration message | Checkout was not implemented at the time of this run. |

## Evidence and authorship

Original F2 graph/nesting/diagram preservation is checked by `ModelTests`. The operational models are group-authored artefacts; final design justification and any model revisions belong to their authors. The assessment prohibits AI-generated models/diagrams. AI assistance used for supporting code, checks and evidence preparation must be disclosed accurately, reviewed by the group and understood by contributors; this note is not a retrospective authorship certification.

Current implementation mappings are in [traceability.md](../traceability.md); execution procedures are in the [demonstration guide](task1-demo-guide.md).
