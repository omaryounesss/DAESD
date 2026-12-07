# Test Plan and Final Check (E4-02)

Coordinated by Mohamed Hamdy (M5). Backlog item E4-02 (#52).

Most routes have already been run live by Omar Abdelaaty. Detailed evidence, with instance keys and their limits, is in the [evidence register](../docs/camunda-documentation/evidence-register.md). This plan does two things:
1. Lists every alternative and exception path in one place, with its evidence.
2. Gives every member one final check on the **merged `main` version** before the demo, so the evidence matches what we submit.

**Status key:** ✅ evidence exists · ⏳ not yet observed live

## Functionality 1: Product listing

| ID | Path | Evidence (instance key) | Status | Final check by |
|---|---|---|---|---|
| F1-M | Valid, non-organic → published | Integration tests; screenshot F1-1 | ✅ | M1 Omar Younes |
| F1-A1 | Invalid details → correction → revalidated | Version-3 native run; screenshot F1-2 | ✅ (older version) | M1 Omar Younes |
| F1-V | Organic verified (`GB-ORG-05`) | 2251799869051645; M5 run `LST-20261117122612184` | ✅ | M5 Mohamed Hamdy |
| F1-E1a | Rejected claim → remove claim | 2251799869052466 | ✅ | M2 Mohamed Alabweh |
| F1-E1b | Rejected claim → withhold | 4503599682374083 | ✅ | M2 Mohamed Alabweh |
| F1-E2a | Service down → 3 timeouts → admin approves | 4503599682374333 | ✅ | M5 Mohamed Hamdy |
| F1-E2b | Service down → 3 timeouts → admin rejects | 6755399496057319 | ✅ | M5 Mohamed Hamdy |
| F1-E2c | Admin review overdue (24 h escalation) | Configured; not observed live | ⏳ | M4 Omar Abdelaaty |

## Functionality 2: Inventory and seasonal availability

| ID | Path | Evidence (instance key) | Status | Final check by |
|---|---|---|---|---|
| F2-E1 | Invalid update → correction | 2251799869042170 | ✅ | M3 Zaineldin Sharaf |
| F2-E1b | 3 invalid attempts → admin allows correction | 4503599682365771 | ✅ | M3 Zaineldin Sharaf |
| F2-E1r | Admin rejects | 2251799869049739 | ✅ | M3 Zaineldin Sharaf |
| F2-A1 | Zero stock → unavailable + notification | 6755399496049633 | ✅ | M4 Omar Abdelaaty |
| F2-A3 | Outside season / seasonal catch-up | F2 register, 24 Nov | ✅ | M4 Omar Abdelaaty |
| F2-D | Duplicate paid order → deducted once | 2251799869046749 / 2251799869046908 | ✅ | M5 Mohamed Hamdy |
| F2-T | 48 h review timeout (5-second test copy) | 6755399496053687 | ✅ (test copy) | M4 Omar Abdelaaty |
| F2-N | Low-stock notification received | F1 2251799869051645 → F2 6755399496056666 | ✅ | M5 Mohamed Hamdy |

## Certification service

| ID | Test | Evidence | Status | Owner |
|---|---|---|---|---|
| S-1 | Answer rules (13 unit tests) | `mvn test` | ✅ | M5 |
| S-2 | Service answers the real F1 process (4 tests) | `mvn test` | ✅ | M5 |
| S-3 | Live on UWE Frenchay 2026 | Run 17 Nov; PR #62 review | ✅ | M5 |

## Checks across the models

| ID | Check | Owner |
|---|---|---|
| C-1 | Every path above exists in the operational BPMN | M3 Zaineldin Sharaf |
| C-2 | Every path above is in the traceability table | M1 Omar Younes |
| C-3 | Food-law paths (allergens, organic claims) are covered in the LESP evaluation | M2 Mohamed Alabweh |

## Final check: how to record it

After merging into `main`, each owner reruns their rows once, or confirms the recorded instance in Operate, and adds a screenshot to `tests/evidence/` named by row ID (for example `F2-D-operate.png`).
