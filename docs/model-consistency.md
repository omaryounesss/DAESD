# Model Consistency and Task 2 Readiness

| | |
|---|---|
| **Project** | Online Food Marketplace – UFCFTR-30-3, Assessment Task 1 |
| **Use case** | Use Case 1 – Producer Product Listing and Inventory Management |
| **Backlog item** | Sprint 3: *Model consistency and Task 2 readiness* (lead: Omar Younes, M1; all members) |
| **Checked** | 30 November 2026, against `main` and the F2 executable model and worker |
| **Related** | [traceability.md](traceability.md) · [case-study-analysis.md](case-study-analysis.md) · [selected-functionalities.md](selected-functionalities.md) · [lesp-evaluation.md](lesp-evaluation.md) |

---

## 1. Summary

**The chain from stakeholder goals to execution is consistent in its names and structure.** Every i\* actor appears as a BPMN pool or lane. Each Use Case 1 SR goal is a strategic sub-process. Each strategic sub-process is expanded by one operational model. The F2 executable process keeps every element name from Zain's operational model unchanged.

**Five issues weaken the chain, and three of them matter for Task 2:**

1. F1 and F2 do **not yet share one product catalogue**.
2. Producers interact with the two functionalities **in two different ways**.
3. Seasonal changes have **two competing mechanisms**.

Section 4 lists every issue with an owner. Section 5 sets out what Task 2 can reuse and what must change first.

## 2. Method

1. **Model elements were extracted automatically.** Every element name, gateway condition, message, timer, job type and called process was pulled from every `.bpmn` file and from both piStar models (`sd-model.txt`, `sr-model.txt`).
2. **Each level was compared with the one above it.** The comparison followed the progression the brief grades: i\* SD/SR → strategic BPMN → operational BPMN → executable BPMN → implementation (workers and services) → test evidence.
3. **Each result was checked against [traceability.md](traceability.md).** Wherever the models differ, the difference is either documented there or listed as an issue in section 4.

The F2 executable model and worker were checked from the F2 branch, which has not been merged into `main` (Meeting 07, decision D1). F1 implementation details are taken from the Camunda check in traceability.md §5.

## 3. Consistency checks

✔ consistent · ◐ consistent with a documented difference · ✘ inconsistent (see section 4)

| # | Check | Result | Evidence |
|---|---|---|---|
| C1 | Actors are the same in i\* and BPMN | ✔ | 7 SD actors = Customer, Producer and the 3 service pools, plus the Platform and Administrator lanes of the Marketplace pool |
| C2 | Each Use Case 1 SR goal is a strategic sub-process | ✔ | *Product published* → *Manage product listings*; *Availability kept accurate* → *Manage inventory and availability* |
| C3 | Each strategic sub-process is expanded by an operational model | ✔ | `product-listing.bpmn` and `inventory-seasonal-availability.bpmn` |
| C4 | SR tasks appear as operational activities | ◐ | All 12 Platform SR tasks map to an operational element or, for *Update availability automatically*, to the F2 process as a whole. Two are renamed and documented in traceability.md (*Request manual review* → sub-process *Manually review certification*; *Check with certification service* → *Request certification verification*). |
| C5 | Business rules become gateways in the operational and executable models | ✔ | BR-01 *Product details valid?*; BR-02 *Certification verified?*; BR-03 *Retry attempts remaining?* and *Correction attempts exceeded?*; BR-04 *Stock at zero?*; BR-05 *Within season?* |
| C6 | F2 executable keeps the operational names | ✔ | Name-by-name comparison: identical. The executable only adds the three message names and a process name, and makes *Keep product unavailable* a service task. |
| C7 | F1 executable keeps the operational names | ◐ | Three producer message events became Tasklist user tasks, as documented in traceability.md §5 |
| C8 | Strategic message flows reappear in the operational models | ✘ | Strategic flows *Certification check request* / *Certification result* are named *Certification verification request* / *result* in F1 (issue I-08) |
| C8b | Every operational message flow has a strategic counterpart | ✔ | Fixed in Sprint 3: strategic flows *Listing outcome and corrections*, *Stock update correction request* and *Stock alerts* added (I-05, I-14) |
| C9 | Operational message flows are labelled | ✘ | Strategic: 16 of 16 labelled. F1: 2 of 10. F2: 0 of 8 (I-07) |
| C10 | Data stores match | ◐ | *Product catalogue* and *Traceability records* exist at every level (capitalisation differs). F1 adds *Certification Records*, an operational refinement with no strategic or i\* equivalent. |
| C11 | The paid-order trigger has the same source at every level | ✘ | i\* and strategic BPMN: internal to the marketplace (*Process orders and payments* writes the catalogue). F2: a message from the *Payment Provider* pool (I-06). |
| C12 | Notifications use the same channel | ✘ | F2 sends stock alerts through the Notification Service, matching i\* dependency *Reliable delivery of confirmations and alerts*. F1 messages the producer directly. The strategic model has no flow from *Manage inventory and availability* to the Notification Service (I-05). |
| C13 | Seasonal behaviour has one mechanism | ✘ | F2 operational: two timer start events with fixed dates. Implementation: the worker's own scheduler updates the catalogue without starting a Camunda instance (I-03). |
| C14 | F1 and F2 share one product catalogue | ✘ | F2 reads and writes its own SQLite catalogue, seeded with demo product P1; its evidence notes state it was not tested with a shared F1 catalogue. No shared catalogue component exists on `main`, so a product published by F1 is not visible to F2 (I-01). |
| C15 | Producers interact the same way in both functionalities | ✘ | F1: producer completes Camunda Tasklist user tasks. F2: producer is external and publishes messages. The operational models show the producer as an external pool in both (I-02). |
| C16 | Analysis exception flows are implemented | ✘ | F2-E2 and BR-12 (a failed notification is recorded, with a fallback) appear in neither the F2 model nor the worker (I-10) |
| C17 | The strategic model is non-executable | ✔ | Fixed in Sprint 3: all three processes are non-executable (I-11) |
| C18 | Supporting documents agree with each other | ✘ | The i\* README maps *Request manual review* to the "Administrator lane"; traceability.md row 1.7 correctly says it has no strategic element (I-12) |
| C19 | The repository shows the implementation | ✘ | `camunda/`, `services/` and `tests/` are empty on `main`. traceability.md links to `camunda-variables.md` and `tests/camunda-f1`, which do not exist on `main` (I-04). |
| C20 | Names and conventions are consistent across the repository | ✘ | Member names differ between README/roles and sprint-plan/meetings. Process IDs and job types follow different conventions in F1 and F2 (I-09, I-13). |

## 4. Issues and fixes

Ordered by impact on the Sprint 3 mark and on Task 2.

| ID | Severity | Issue | Fix | Owner |
|---|---|---|---|---|
| I-01 | **High** | No shared catalogue: F2 has its own SQLite store and F1 does not write to it. Every model level shows one *Product catalogue*. | One catalogue component that both processes use. F1's *Save product to catalogue* writes to it, and F2's worker reads and writes the same records. Until then, state the limitation in the demo. | M4 with M1 |
| I-02 | **High** | F1 producer uses Tasklist user tasks; F2 producer sends messages. | For Task 2, use F2's pattern for both: an external producer interface publishes messages, which matches both operational models. Document the reason F1 differs for now. | M4 |
| I-03 | **High** | Two seasonal mechanisms (Meeting 07, D3 still open). The fixed timer dates also fire once for the whole process, not per product. | Replace both fixed timers with one daily cycle timer (`R/P1D`) whose first service task applies due season changes, reusing the worker's existing logic. Every seasonal change then appears in Operate, and the timer events promised in traceability row 2.4 remain. | M3 and M4 |
| I-04 | **High** | Implementation and test evidence are not on `main`; links in traceability.md are broken there. | Merge the reviewed F1 and F2 branches before the review, add run instructions to the README, and re-check every link. | M5 with all |
| I-05 | Medium | Notification channel differs (C12), and the strategic model omits stock alerts. | Strategic: **fixed** – message flow *Stock alerts* added from *Manage inventory and availability* to the Notification Service. F1: route producer notifications through the Notification Service, or document why not. | M1 (strategic), M3 (F1) |
| I-14 | Medium | The strategic model has no message flow from the Marketplace back to the Producer, but both operational models send to the Producer (corrections, listing outcome). | **Fixed** – strategic model now has *Listing outcome and corrections* (*Manage product listings* → Producer) and *Stock update correction request* (*Manage inventory and availability* → Producer). | M1 |
| I-06 | Medium | The paid-order message comes from the Payment Provider in F2 but from the marketplace's own ordering process at the higher levels. | Replace the *Payment Provider* pool with a collapsed pool for the Use Case 2 ordering process, so the source of *Order paid* matches *Process orders and payments* in the strategic model and the Task 2 integration point. | M3 |
| I-07 | Medium | 16 operational message flows are unlabelled. | Label each with its strategic or i\* name, e.g. *Stock and season update*, *Correction request*, *Out-of-stock alert*, *Order paid*. | M3 |
| I-08 | Low | Certification flow names differ between strategic and F1. | Rename the two F1 flows to *Certification check request* / *Certification result*. | M3 |
| I-09 | Low | F1 process ID `product-listing-publication` vs F2 `Process_0g8kz9d`; job types unprefixed in F1, `f2-` in F2. | Give F2 a meaningful ID (e.g. `inventory-seasonal-availability`) and agree one job-type convention before Task 2. | M4 |
| I-10 | Medium | Notification failure (F2-E2, BR-12) is not handled. | Error path on the notification send tasks: record the failure and fall back, e.g. show the alert on the producer's dashboard. | M3 and M4 |
| I-11 | Low | Strategic process marked executable. | **Fixed** – *Executable* switched off on the Marketplace process. | M1 |
| I-12 | Low | i\* README contradicts traceability row 1.7. | Change the README row to "inside *Manage product listings*; Administrator user tasks in the operational model". | M2 |
| I-13 | Low | Member names are written differently across documents. | Use one form of each name everywhere; it matters when markers match people to contributions. | M5 |

## 5. Task 2 readiness

### 5.1 Components that carry forward

| Component | What it is | Interface | Reuse in Task 2 |
|---|---|---|---|
| F1 process `product-listing-publication` | Executable listing, validation, certification and publication | Camunda process; Forms `product-listing-form`, `product-correction-form`, `rejected-organic-claim-form` | Producer listing journey. Needs the shared catalogue (I-01) and the external producer interface (I-02). |
| F2 process | Executable stock, season and paid-order handling | Messages `f2-stock-update`, `f2-stock-corrected` (correlated on `updateId`), `f2-order-paid`; Form `f2-inventory-review` | Inventory behind the whole product. `f2-order-paid` is the hook for Use Case 2 ordering. |
| `check_product_stock_status` | Reusable called process | Call activity returning `quantity` | Any process that needs current stock, e.g. checkout availability (BR-06) |
| `record_product_traceability` | Reusable called process | Call activity producing `traceabilityRecord` | Use Case 3 incident handling (BR-10) |
| Inventory worker (`services/inventory-service`) | Python job worker: validation, stock rules, notifications, idempotent job handling | Job types `f2-validate-quantity`, `f2-validate-season`, `f2-save-update`, `f2-reduce-stock`, `f2-available`, `f2-unavailable`, `f2-notify-low`, `f2-notify-zero`, `f2-request-correction`, `f2-save-final`, `f2-retrieve-stock` | Inventory service. Becomes the owner of the shared catalogue's stock fields. |
| Simulated certification service | Returns verified, rejected or unavailable | Job type `request-certification-verification`; reply message `certification-result` correlated on `listingId` | Stays a stub; swap for a real certification API without changing the process |

### 5.2 Why these are a credible foundation

- **Contracts are explicit.** Every interaction crosses a named message or job type, so a Task 2 component can replace one side without touching the other.
- **Reuse is already designed in.** Stock checks and traceability recording are called processes, not copied logic.
- **Business rules sit in one place.** The availability rule (`available = quantity > 0 and withinSeason`) lives in the worker, so every path applies it identically.
- **Repeated work is safe.** Job results are stored per job key, and orders are deducted once per `orderId`, so retries do not change stock twice.
- **Secrets stay out of the code.** Credentials are loaded from configuration, never from source.

### 5.3 What Task 2 needs first

Do these in order. Each one removes an inconsistency from section 4.

1. **One catalogue (I-01):** a single catalogue service that F1 and F2 both use, replacing the demo SQLite store.
2. **One producer channel (I-02):** a producer interface whose backend publishes messages. Camunda credentials stay on the backend.
3. **One seasonal mechanism (I-03):** the daily cycle timer.
4. **Real notification delivery with a failure path (I-10):** an outbox and email adapter, as proposed in the F2 roadmap.
5. **Ordering integration:** the Use Case 2 ordering process publishes `f2-order-paid` with `productId`, `orderId` and the purchased quantity, and checks stock through `check_product_stock_status` at checkout.

## 6. Keeping this current

Re-run this check before the final review and after every merge into `main`. A check moves to ✔ only when the fix is merged and the linked artefact is updated in the same pull request.

