# DaESD Group Project: Bristol Regional Food Network

**Module:** UFCFTR-30-3 Distributed and Enterprise Software Development (UWE Bristol, 2026–27)
**Assessment:** Task 1, Group Project and In-class Demonstration
**Use case:** Use Case 1, Producer Product Listing and Inventory Management

## Overview

A marketplace where local producers list products for customers in the Bristol region. Our Task 1 work covers how producers list products and keep stock and seasonal availability accurate.

### The two major functionalities

1. **F1: Product listing, validation and publication.** The producer submits product details; the platform validates them, checks any organic claim with a simulated certification service, records traceability data and publishes the product.
2. **F2: Inventory and seasonal availability.** The producer updates stock and season dates; paid orders reduce stock. A product is available only when stock is above zero and today is within its season. Low and zero stock trigger notifications.

## Team

| Member | Name | Student ID | Responsibility |
|---|---|---|---|
| 1 | Omar Younes | 24061906 | Business analysis, strategic BPMN, traceability |
| 2 | Mohamed Abweh | 24061946 | Stakeholder analysis, i* models, LESP evaluation |
| 3 | Zain-Eldin Sharaf | 24061907 | Operational BPMN for F1 and F2 |
| 4 | Omar Fathy | 23077327 | Camunda 8 processes, forms, workers and integration |
| 5 | Mohamed Ahmed | 24062049 | Certification service, testing, project evidence and repository |

Full role breakdown: [docs/roles.md](docs/roles.md)

## Repository map

| Folder | What is in it |
|---|---|
| `models/` | i* SD and SR models, strategic BPMN, operational BPMN for F1 and F2, with exports |
| `camunda/f1/`, `camunda/f2/` | Executable Camunda 8 BPMN files and Camunda Forms, each with a runbook |
| `services/certification-service/` | Simulated organic-certification service (Java job worker) |
| `services/inventory-service/` | Shared inventory worker, season scheduler and notification service (Python) |
| `tests/` | Test plan, automated tests and screenshot evidence |
| `docs/` | Analysis, scope, traceability, model consistency, LESP evaluation, demo guide, meetings, contribution matrix |
| `scripts/` | Build and deployment helpers |

## Running the artefacts

All processes run on the **UWE Frenchay 2026** Camunda 8 cluster (region `lhr-1`). Each worker needs its own API client from the cluster's **API** tab (scope: Orchestration Cluster API). Never commit credentials.

| What | Runbook |
|---|---|
| F1 processes and forms | [camunda/f1/README.md](camunda/f1/README.md) |
| F2 processes and forms | [camunda/f2/README.md](camunda/f2/README.md) |
| Certification service (needed for organic F1 routes) | [services/certification-service/README.md](services/certification-service/README.md) |
| Customer ordering (paid orders that reduce stock) | [docs/customer-ordering.md](docs/camunda-documentation/customer-ordering.md) |
| Full demonstration, step by step | [docs/task1-demo-guide.md](docs/camunda-documentation/task1-demo-guide.md) |

Quick start:
1. Deploy the F1 and F2 bundles (see the runbooks or `scripts/deploy_f1.py`, `scripts/deploy_ordering.py`).
2. Start the certification service and the inventory worker, and keep both running.
3. In Tasklist, start **product-listing-publication** (F1); in Operate, follow the instance.

## Testing and evidence

| Evidence | Where |
|---|---|
| Test plan: every alternative and exception path, with owner and evidence | [tests/test-plan.md](tests/test-plan.md) |
| Coverage against the brief, with live instance keys | [docs/task1-coverage-checklist.md](docs/camunda-documentation/task1-coverage-checklist.md) |
| F1 screenshots from UWE Frenchay 2026 | [tests/evidence/camunda-f1/](tests/evidence/camunda-f1/) |
| Live checks and rehearsal (25 Nov) | [docs/task1-verification-2026-11-25.md](docs/camunda-documentation/task1-verification-2026-11-25.md) |
| [Checkout rehearsal (7 Dec)](docs/evidence/2026-12-07-f2-checkout.json) | Four completed scenarios, simulated payment and notification receipts |
| Certification service tests (17) | `cd services/certification-service && mvn test` |

## Models and consistency

| Document | Where |
|---|---|
| Case-study analysis | [docs/case-study-analysis.md](docs/case-study-analysis.md) |
| Selected functionalities and backlog | [docs/selected-functionalities.md](docs/selected-functionalities.md) |
| Traceability: i* → strategic → operational → Camunda | [docs/traceability.md](docs/traceability.md) |
| Model consistency and Task 2 readiness | [docs/model-consistency.md](docs/model-consistency.md) |
| Legal, ethical, social and professional evaluation | [docs/lesp-evaluation.md](docs/lesp-evaluation.md) |

## Project management

- **Kanban board:** [DAESD – Use Case 1 Board](https://github.com/users/MOHAMEDAHMED947/projects/1)
- **Backlog:** [GitHub Issues](https://github.com/omaryounesss/DAESD/issues), with IDs matching the scope document
- **Sprints:** [GitHub Milestones](https://github.com/omaryounesss/DAESD/milestones)
- **Sprint plan:** [docs/sprint-plan.md](docs/sprint-plan.md)
- **Meetings:** [docs/meetings](docs/meetings/README.md)

| Sprint | Dates | Focus |
|---|---|---|
| Sprint 1 | 12 Oct – 1 Nov 2026 | Strategic analysis and project setup |
| Sprint 2 | 2 Nov – 22 Nov 2026 | i* and operational models; first automation |
| Sprint 3 | 23 Nov – 10 Dec 2026 | Final implementation, integration and demonstration |

## Contribution

The [contribution matrix template](docs/contribution-matrix-template.docx) and [contribution proposal](docs/task1-contribution-proposal.md) support the final group agreement. Each member must confirm their contribution and sign the final matrix before submission.
