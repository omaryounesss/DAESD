# Test Plan: Alternative and Exception Paths (E4-02)

Coordinated by Mohamed Hamdy (M5). Backlog item E4-02 (#52).
Paths come from `docs/selected-functionalities.md` §3–4.

Every path already tested once is **run again by one member on the final version** (after merging into `main`), so the evidence matches what we submit. Each member owns a few final runs.

**Status key:** ✅ passed with evidence · ⏳ to run · ⚠️ not implemented yet

## Who does what

| Member | Part in testing |
|---|---|
| M1 Omar Younes | Final runs of the F1 main paths; checks every tested path appears in the traceability table |
| M2 Mohamed Alabweh | Final runs of the paths tied to food law (missing allergens, rejected organic claim) |
| M3 Zaineldin Sharaf | Checks each path follows the operational BPMN; final runs of F2 invalid-update paths |
| M4 Omar Abdelaaty | Automated F1 tests; F2 live tests; timers, timeout and notification paths |
| M5 Mohamed Hamdy | Test plan and evidence folder; certification service tests; new F2 tests (restock, duplicate order) |

## Functionality 1: Product listing (process `product-listing-publication`)

| ID | Path | How to trigger | Expected result | Status | Evidence so far | Final run by |
|---|---|---|---|---|---|---|
| F1-M | Main path, no organic claim | Valid form, organic unticked | Listing published | ✅ | Omar A.'s screenshots (issues #3–#6); `tests/camunda-f1` | M1 |
| F1-A1 | Invalid data → correction loop | Price 0 or negative quantity | Correction form appears; resubmission re-validated | ✅ | `tests/camunda-f1`; live screenshots | M1 |
| F1-A1b | Missing allergen information | Leave allergens empty | Rejected with a reason; not published | ⏳ | | M2 |
| F1-A2 | No organic claim | Organic unticked | Certification step skipped | ✅ | as F1-M | M1 |
| F1-V | Organic claim verified | `GB-ORG-05` | Published as "Verified organic" | ✅ | Live run 17 Nov (`LST-20261117122612184`); service tests | M5 |
| F1-E1a | Claim rejected → remove claim | `GB-ORG-99`, then "remove claim" | Published, not shown as organic | ✅ | `tests/camunda-f1`; Omar A. live run | M2 |
| F1-E1b | Claim rejected → withhold | `GB-ORG-99`, then "withhold" | Listing withheld | ✅ | `tests/camunda-f1` | M2 |
| F1-E2 | Service unavailable | `GB-ORG-00` | 3 timeouts (30 s apart), then administrator review | ✅ | Omar A. live run; `CertificationServiceProcessTest` | M5 |
| F1-E2b | Manual review approves / withholds | Admin decision in Tasklist | Published / withheld | ✅ | `tests/camunda-f1` | M4 |
| F1-E2c | Manual review overdue | Review left over 24 h | Escalation recorded, review stays open | ✅ | `tests/camunda-f1` (simulated time) | M4 |

## Functionality 2: Inventory and seasonal availability (process `Process_0g8kz9d`)

| ID | Path | How to trigger | Expected result | Status | Evidence so far | Final run by |
|---|---|---|---|---|---|---|
| F2-M | Valid stock update | Quantity 20, in season | Saved, product available | ✅ | Omar A.'s live report, 23 Nov | M4 |
| F2-A1 | Stock reaches zero | Paid orders until quantity 0 | Unavailable; zero-stock notification recorded | ✅ | Omar A.'s live report | M4 |
| F2-L | Low stock | Quantity 3 (threshold 5) | Low-stock notification recorded | ✅ | Omar A.'s live report | M4 |
| F2-A2 | Restocked in season | Quantity 0 → 12 within season | Available again | ⏳ | | M5 |
| F2-A3 | Restocked out of season | Quantity > 0, outside season dates | Stays unavailable | ✅ | Omar A.'s live report | M3 |
| F2-A4 | Season start/end timer | Timer reaches season date | Availability recalculated | ⏳ | Not demonstrated yet (E2-05) | M4 |
| F2-E1 | Invalid update | Quantity −1, or end date before start | Correction requested; waits for corrected update | ✅ | Omar A.'s live report | M3 |
| F2-E1b | 3 invalid attempts → admin review | Three invalid submissions | Administrator review task in Tasklist | ✅ | Omar A.'s live report | M3 |
| F2-E1c | Review timeout | Review left over 48 h | Timeout path followed | ⏳ | Not demonstrated yet | M4 |
| F2-E2 | Notification fails | Simulate failed delivery | Failure recorded | ⚠️ | Notifications recorded, not sent (E2-06) | M4 |
| F2-D | Duplicate paid order | Same order ID sent twice | Stock deducted only once | ⏳ | | M5 |

## Certification service (`services/certification-service`)

| ID | Test | Status | Evidence | Owner |
|---|---|---|---|---|
| S-1 | Answer rules for every code (13 unit tests) | ✅ | `mvn test` | M5 |
| S-2 | Service answers the real F1 process (4 tests) | ✅ | `mvn test` | M5 |
| S-3 | Live on UWE Frenchay 2026 | ✅ | Run 17 Nov; review on PR #62 | M5 |

## Checks across the models

| ID | Check | Status | Owner |
|---|---|---|---|
| C-1 | Every tested path exists in the operational BPMN | ⏳ | M3 |
| C-2 | Every tested path is listed in the traceability table | ⏳ | M1 |
| C-3 | Paths tied to legal points (allergens, organic claims) are noted for the LESP evaluation | ⏳ | M2 |

## How to record evidence

For every live run, save into `tests/evidence/`:
1. An Operate screenshot of the instance path, named by test ID (`F2-A2-operate.png`)
2. Worker or service log lines, where relevant
3. The process instance key, added to the Evidence column above
