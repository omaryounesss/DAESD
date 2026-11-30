# Model Consistency and Task 2 Readiness

| | |
|---|---|
| **Project** | Online Food Marketplace – UFCFTR-30-3, Assessment Task 1 |
| **Use case** | Use Case 1 – Producer Product Listing and Inventory Management |
| **Backlog item** | Sprint 3: *Model consistency and Task 2 readiness* (lead: Omar Younes, M1; all members) |
| **Checked** | 30 November 2026, against `main` and the integration candidate `review/task1-integration-evidence-20261124` (PR #64) |
| **Related** | [traceability.md](traceability.md) · [lesp-evaluation.md](lesp-evaluation.md) · [case-study-analysis.md](case-study-analysis.md) · [selected-functionalities.md](selected-functionalities.md) |

---

## 1. Summary

**The chain from stakeholder goals to execution holds.** Every i\* actor appears as a BPMN pool or lane. Each Use Case 1 SR goal is a strategic sub-process, each strategic sub-process is expanded by one operational model, and each operational model has an executable process that keeps its gateways and business rules. In the integration candidate, F1 and F2 share one catalogue and both use Tasklist forms for the producer.

**What still breaks the chain:**

1. **The ordering demonstration copies the F2 inventory logic** instead of calling it through `f2-order-paid`, and exists in two files with the same process ID.
2. **`traceability.md` and `README.md` are corrupted** on the integration branch: 49 arrows and the separators were lost in an encoding conversion.
3. **Two consistency reviews and two LESP documents** exist on the integration branch.
4. **None of the implementation is on `main` yet.**

Everything else is either documented or a small naming fix. Section 4 lists every issue with an owner. Section 5 sets out what Task 2 can reuse.

## 2. Method

1. **Model elements were extracted automatically.** Every element name, gateway condition, message, timer, form, job type and called process was pulled from every `.bpmn` file, and both piStar models (`sd-model.txt`, `sr-model.txt`) were read.
2. **Each level was compared with the one above it:** i\* SD/SR → strategic BPMN → operational BPMN → executable BPMN → implementation (workers and services) → test evidence.
3. **Each result was checked against [traceability.md](traceability.md).** A difference counts as consistent (◐) only if it is documented there.
4. **The integration candidate's Python tests were run:** 55 passed. The embedded Java route tests were not run for this review.

This review builds on, and replaces, the 24 November review on the integration branch (`task1-model-consistency-review.md`). Its decisions C1–C3 (native forms, message-based seasons, lane grouping) are adopted below as documented refinements.

## 3. Consistency checks

✔ consistent · ◐ consistent with a documented difference · ✘ inconsistent (see section 4)

| # | Check | Result | Evidence |
|---|---|---|---|
| C1 | Actors are the same in i\* and BPMN | ✔ | 7 SD actors = Customer, Producer and the 3 service pools, plus the Platform and Administrator lanes of the Marketplace pool |
| C2 | Each Use Case 1 SR goal is a strategic sub-process | ✔ | *Product published* → *Manage product listings*; *Availability kept accurate* → *Manage inventory and availability* |
| C3 | Each strategic sub-process is expanded by an operational model | ✔ | `product-listing.bpmn` and `inventory-seasonal-availability.bpmn` |
| C4 | SR tasks appear as operational activities | ◐ | All 12 Platform SR tasks map to an operational element or, for *Update availability automatically*, to the F2 process as a whole. Two renames are documented in traceability.md (*Request manual review* → *Manually review certification*; *Check with certification service* → *Request certification verification*). |
| C5 | Business rules become gateways at operational and executable level | ✔ | BR-01 *Product details valid?*; BR-02 *Certification verified?*; BR-03 *Retry attempts remaining?*, *Correction attempts exceeded?*; BR-04 *Stock at zero?*; BR-05 *Within season?* |
| C6 | F2 executable keeps the operational names | ◐ | All tasks and gateways kept. Documented refinements: producer message events became forms (*Update stock and seasonal availability*, *Correct stock and seasonal availability*); season timers became messages. Two undocumented differences: lane *Marketplace Platform* renamed *Marketplace operations*, and *Order paid – reduce stock* written with a hyphen (I-18). |
| C7 | F1 executable keeps the operational names | ◐ | All tasks, sub-processes and gateways kept; three producer message events became forms (*Submit product details*, *Submit corrected product details*, *Decide on rejected organic claim*), documented in traceability.md |
| C8 | Strategic message flows reappear in the operational models | ✔ | Certification flows renamed in the strategic model to *Certification verification request* / *result*, matching F1 (I-08) |
| C8b | Every operational message flow has a strategic counterpart | ✔ | Sprint 3: strategic flows *Listing outcome and corrections*, *Stock update correction request* and *Stock alerts* added (I-05, I-14) |
| C9 | Operational message flows can be traced to strategic flows | ◐ | Strategic: 19 of 19 labelled. Operational flows are mostly unlabelled (F1: 2 of 10, F2: 0 of 8) but are identified by their named send tasks and message events, a valid BPMN convention. Labels on the flows that carry a strategic name would make the trace explicit (I-07). |
| C10 | Data stores match | ◐ | *Product catalogue* and *Traceability records* at every level (capitalisation differs). F1 adds *Certification Records* as an operational refinement. |
| C11 | The paid-order trigger has the same source at every level | ◐ | i\* and strategic: payment is handled by *Process orders and payments*. Operational F2 shows the confirmation arriving from the collapsed *Payment Provider* pool; explained in traceability.md §7 row 2.5 (I-06). Executable: the ordering demonstration copies the inventory logic instead of sending `f2-order-paid` (I-16). |
| C12 | Notifications use the same channel | ◐ | F2 alerts go to the Notification Service at every level (now a separate simulated receiver with a durable outbox). F1 notifies the producer directly; the reason is given in traceability.md §7 row 2.3 (I-05). |
| C13 | Seasonal behaviour is consistent across levels | ◐ | Operational: timer starts *Season start reached* / *Season end reached*, with no fixed dates (each product's own season dates). Executable: the same two events realised as messages `f2-season-start` / `f2-season-end` from a per-product scheduler, because a BPMN start timer cannot read a product's dates. Same events and names; documented in traceability.md §7 row 2.4 (I-03). |
| C14 | F1 and F2 share one product catalogue | ✔ | F1's *Publish product listing* runs job `f1-publish-product` on the shared worker, writing product, traceability and season schedule to the same store F2 uses. Live evidence: update `omar-update-003` and order `omar-order-008` on an F1-published product. |
| C15 | Producers interact the same way in both functionalities | ✔ | Both use Tasklist forms (F1: `product-listing-form`, `product-correction-form`, `rejected-organic-claim-form`; F2: `f2-stock-update`, `f2-stock-correction`). |
| C16 | Analysis business rules are implemented | ◐ | BR-12 (record each notification outcome; follow up failures): notifications go through a durable outbox that records and retries delivery. No failure path is modelled; treated as a Task 2 enhancement (I-10). |
| C17 | The strategic model is non-executable | ✔ | Sprint 3: all three processes non-executable (I-11) |
| C18 | Supporting documents agree with each other | ✘ | i\* README maps *Request manual review* to the "Administrator lane" (I-12). Two consistency reviews and two LESP documents exist (I-19). `f1-f2-integration.md` still says no live test was performed and refers to an `INSTALL.ps1` that is not in the repository (I-17). |
| C19 | The repository shows the implementation | ✘ | `camunda/`, `services/` and `tests/` exist only on the integration branch, not on `main` (I-04) |
| C20 | Names and conventions are consistent | ✘ | Member names differ between README/roles and sprint plan/meetings; F2 process ID is `Process_0g8kz9d` (I-09, I-13) |
| C21 | One executable definition per process | ✘ | `place-order.bpmn` and `place-order-horizontal.bpmn` share process ID `f2_customer_ordering`; `source/forms/` duplicates two forms in `camunda/f2/forms/` (I-16) |
| C22 | Documents are readable | ✘ | `traceability.md`: 49 arrows replaced by an invisible control character and 4 separators corrupted. `README.md`: 8 lines of garbled characters (I-15) |

## 4. Issues and fixes

| ID | Severity | Issue | Fix | Owner | Status |
|---|---|---|---|---|---|
| I-15 | **High** | `traceability.md` and `README.md` corrupted on the integration branch (C22) | Replace with the repaired UTF-8 versions; check both on GitHub after pushing | M1, M5 | Repaired files supplied |
| I-04 | **High** | Implementation and evidence not on `main` | Follow the integration branch's merge plan: PR #64 → F2 feature → `main`; re-check every link afterwards | M5 with all | Open |
| I-16 | **High** | Ordering demonstration duplicates F2 inventory logic, in two files with one process ID | Keep one file. Better: the ordering process sends `f2-order-paid` to the existing F2 process instead of copying it. Do not call it "F2": it is a Use Case 2 test harness. | M4 | Open |
| I-19 | Medium | Two consistency reviews and two LESP documents | Keep one of each. This document and `lesp-evaluation.md` absorb the 24 November versions; remove those once their authors agree | M1, M2, authors | Open |
| I-17 | Medium | Stale evidence documents (old install steps, personal Windows paths, superseded test counts) | Mark superseded documents clearly or move them to `docs/evidence/`; remove personal paths | M5 | Open |
| I-18 | Low | Lane renamed *Marketplace operations*; hyphen instead of en dash in *Order paid – reduce stock* | Restore the operational names exactly | M4 | Open |
| I-07 | Low | Operational message flows carry no labels | Optional: label only the flows that have a strategic counterpart (*Product details*, *Stock and season update*, *Stock alerts*, *Order paid*). The named send tasks and events already identify the rest. | M3 | Optional |
| I-09 | Low | F2 process ID `Process_0g8kz9d` | Use a meaningful ID such as `inventory-seasonal-availability` | M4 | Open |
| I-12 | Low | i\* README contradicts traceability row 1.7 | Change the row to "inside *Manage product listings*; Administrator user tasks in the operational model" | M2 | Open |
| I-13 | Low | Member names written differently across documents | One form of each name everywhere | M5 | Open |
| I-10 | Low | No modelled failure path for notifications | The outbox covers BR-12 in the implementation; a modelled failure path is a Task 2 enhancement | M3, M4 | Deferred to Task 2 |
| I-01 | — | F1 and F2 did not share a catalogue | Shared worker and `f1-publish-product` | M4 | **Fixed** (PR #64) |
| I-02 | — | F1 and F2 used different producer channels | Both use Tasklist forms | M4 | **Fixed** (PR #64) |
| I-11 | — | Strategic process marked executable | Executable switched off | M1 | **Fixed** |
| I-14 | — | No strategic flow back to the Producer | Two producer flows added to the strategic model | M1 | **Fixed** |
| I-08 | — | Certification flow names differed between strategic and F1 | Strategic labels renamed to *Certification verification request* / *Certification verification result* | M1 | **Fixed** |
| I-03 | — | Seasons are modelled as timers but executed as scheduler messages | Documented as an executable refinement (traceability.md §7, row 2.4) | M3, M4 | **Documented** |
| I-06 | — | Operational F2 shows the paid-order confirmation coming from the Payment Provider | Simplification explained in traceability.md §7, row 2.5 | M1, M3 | **Documented** |
| I-05 | — | F1 notifies the producer directly; F2 uses the Notification Service | Strategic flow added; the difference is explained in traceability.md §7, row 2.3 | M1, M3 | **Documented** |

## 5. Task 2 readiness

### 5.1 Components that carry forward

| Component | Interface | Reuse in Task 2 |
|---|---|---|
| F1 process `product-listing-publication` | Forms `product-listing-form`, `product-correction-form`, `rejected-organic-claim-form` and three certification-review forms; job `f1-publish-product` | Producer listing journey; the forms are replaced by the Task 2 producer interface |
| F2 process `Process_0g8kz9d` | Forms `f2-stock-update`, `f2-stock-correction`, `f2-inventory-review`; messages `f2-order-paid`, `f2-season-start`, `f2-season-end` | Inventory behind the whole product. `f2-order-paid` is the contract for Use Case 2 ordering. |
| `check_product_stock_status` | Call activity, job `f2-retrieve-stock` | Stock check at checkout (BR-06) |
| `record_product_traceability` | Call activity producing the traceability record | Use Case 3 incident handling (BR-10) |
| Shared inventory worker | Job types `f1-publish-product` and `f2-*`; one transaction per job; results cached per job key | Becomes the catalogue and inventory service |
| Season scheduler (in the worker) | Publishes `f2-season-start` / `f2-season-end` per product | Kept; moves into the inventory service |
| Notification receiver and outbox | Local HTTP receiver; durable outbox | Replaced by real email/SMS delivery behind the same outbox |
| Certification service (Java) | Job `request-certification-verification`; reply `certification-result` correlated on `listingId` | Stays a stub; swap for an authoritative certification API |

### 5.2 Why these are a credible foundation

- **Contracts are explicit.** Every interaction crosses a named form, message or job type, so a Task 2 component can replace one side without touching the other.
- **Reuse is designed in.** Stock checks and traceability recording are called processes, and both functionalities already share one worker and catalogue.
- **Business rules sit in one place.** The availability rule (`available = quantity > 0 and withinSeason`) is enforced by the worker on every path.
- **Repeated work is safe.** Job results are cached per job key, orders are deducted once per business order ID, and notifications go through an outbox, so retries do not repeat side effects.
- **Secrets stay out of the code.** Launchers read credentials from a local file or environment; none are in the repository.

### 5.3 What Task 2 needs first

1. **Ordering through the contract (I-16):** the Use Case 2 ordering process sends `f2-order-paid` (product, business order ID, quantity) to F2, after checking stock through `check_product_stock_status`.
2. **A hosted catalogue service:** the shared SQLite file works for one worker on one machine; Task 2 needs a service with authenticated, per-producer access.
3. **A producer interface** that replaces Tasklist forms while keeping the same form fields and process variables.
4. **Real notification delivery** behind the existing outbox, with a modelled failure path (I-10).

## 6. Keeping this current

Re-run this check after every merge into `main`. A check moves to ✔ only when the fix is merged and the linked artefact is updated in the same pull request.
