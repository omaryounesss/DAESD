# Execution and Test Evidence

| | |
|---|---|
| **Project** | Online Food Marketplace – UFCFTR-30-3, Assessment Task 1 |
| **Scope** | Functionality 1 (listing and publication), Functionality 2 (inventory and seasonal availability), and the ordering hand-off used to test F2 |
| **Environment** | Camunda 8 SaaS, UWE Frenchay 2026 cluster (region `lhr-1`) |
| **Related** | [Traceability](../traceability.md) · [Model consistency](../model-consistency.md) · [F1 mapping](camunda-variables.md) · [F2 mapping](f2-tasklist-refinement.md) · [Season scheduler](f2-season-scheduler.md) · [Customer ordering](customer-ordering.md) |

This register lists what has been shown, where the evidence is, and what has not been shown live.

## 1. Automated tests

| Suite | What it covers | Result |
|---|---|---|
| Python (`tests/test_*.py`) | Business rules, stock and season validation, idempotent order deduction, season scheduler, notification outbox and receipts, deployment bundles, F1–F2 catalogue integration | 53 passed |
| F1 process routes (`tests/camunda-f1`) | Every F1 route: valid, invalid then corrected, organic verified, rejected and removed, rejected and withheld, service unavailable with manual review | Run in CI |
| F2 process routes and BPMN validation (`tests/camunda-f2`) | F2 routes and schema validation of the deployed models | Run in CI |
| Certification service (`services/certification-service`) | Certification registry and the job/message contract | Run in CI |

All four suites run on every push through the GitHub Actions workflow [`task1-verification.yml`](../../.github/workflows/task1-verification.yml), which keeps the test reports as artefacts.

## 2. Functionality 1 on the UWE cluster (15 November 2026)

Ten Operate and Tasklist screenshots, one per route, with instance keys: [tests/evidence/camunda-f1](../../tests/evidence/camunda-f1/README.md).

| Route | Instance key | Outcome |
|---|---|---|
| Valid, non-organic | 2251799867429824 | Published |
| Invalid details, corrected and revalidated | 4503599681090319 | Published |
| Organic claim verified (`GB-ORG-05`) | 4503599681090494 | Published as verified organic |
| Organic claim rejected, producer removed the claim (`GB-ORG-99`) | 6755399494773083 | Published as non-organic |
| Organic claim rejected, producer withheld the listing | 6755399494773276 | Listing withheld |
| Service unavailable (`GB-ORG-00`): three timeouts, then administrator manual review | 2251799867430006 | Published after manual verification |

## 3. Functionality 2 on the UWE cluster (24 November 2026)

Producer forms used through Tasklist; results checked in Operate and in the catalogue.

| Case | Instance key | Result |
|---|---|---|
| Invalid dates, then corrected through the correction form | 2251799869042170 | Completed; quantity 3 saved |
| Three invalid attempts, administrator allows another correction | 4503599682365771 | Completed after the review form |
| Administrator rejects a repeated invalid update | 2251799869049739 | Completed on the rejection branch |
| Season start reached (scheduler message) | 2251799869044581 | Completed; season start applied |
| Season end reached (scheduler message) | 2251799869044656 | Completed; season end applied |
| Stock set to zero | 6755399496049633 | Product unavailable; out-of-stock notification received |
| Season start with zero stock | 2251799869045144 | Product correctly stayed unavailable |
| Paid order reduces stock (2 units) | 2251799869046749 | Quantity 5 → 3 |
| Same order sent again with a different message ID | 2251799869046908 | Quantity stayed 3; one order record |

All main instances completed with no incidents. The simulated Notification Service recorded the correction, low-stock and out-of-stock receipts.

## 4. Ordering hand-off to F2 (7 December 2026)

Four checkout cases run end to end on the UWE cluster, from the ordering process through `f2-order-paid` into F2. Full record: [docs/evidence/2026-12-07-f2-checkout.json](../evidence/2026-12-07-f2-checkout.json).

| Case | Instance key | Result |
|---|---|---|
| Successful purchase (3 units) | 4503599684666287 | Accepted; payment captured; stock 4 → 1; low-stock notification |
| Payment declined | 4503599684666617 | Rejected; stock unchanged |
| Insufficient stock (2 requested, 1 left) | 6755399498345651 | Rejected; no payment taken |
| Last item | 2251799872105709 | Accepted; stock 1 → 0; out-of-stock notification |

Overall status: **PASS**.

## 5. Connected F1/F2 verification (24 November 2026)

The connected F1 version 11 and shared inventory worker were exercised after recovery from a paused cluster. All certification decisions used synthetic fixtures.

| Scenario | Instance key | Recorded outcome |
|---|---|---|
| Verified organic | 2251799869051645 | Published; product LST-20261124171942254 persisted |
| Rejected claim, removed | 2251799869052466 | Published as non-organic |
| Rejected claim, withheld | 4503599682374083 | Listing withheld; no product published |
| Three timeouts, manual approval | 4503599682374333 | Three attempts; published after simulated review |
| Three timeouts, manual rejection | 6755399496057319 | Three attempts; withheld |
| F1 product selected in native F2 stock update | 6755399496056666 | Quantity 12 → 3; available; separate low-stock receipt recorded |
| Earlier connected F2 stock update | 4503599682343002 | Quantity 40; revision 3 |
| Earlier connected F2 paid-order deduction | 4503599682344882 | Quantity 40 → 37; revision 4 |
| Isolated F2 review timeout | 6755399496053687 | Five-second test fixture completed; assessed PT48H unchanged |

The earlier F2 administrator rejection was seeded at correction counter 3 rather than repeating all three attempts. Historical embedded engine runs encountering loopback permission failures did not establish route-test passes. These qualifications and the earlier detailed records remain available in Git history.

## 6. Verification limits

| Behaviour | How it is covered instead |
|---|---|
| F2 48-hour administrator review timeout | Isolated test copy with a five-second timer (`tests/fixtures/f2-review-timeout-test.bpmn`); the assessed model keeps PT48H |
| F1 24-hour manual-review escalation | Process-route test in CI |
| Real email or SMS delivery | Simulated Notification Service with a durable outbox and receipts |
| Real payment | Simulated payment service |
| Producer authentication and product ownership | Not implemented in Task 1; required for Task 2 (see [LESP evaluation](../lesp-evaluation.md) E4) |
