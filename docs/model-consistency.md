# Model Consistency and Task 2 Readiness

| | |
|---|---|
| **Project** | Online Food Marketplace – UFCFTR-30-3, Assessment Task 1 |
| **Use case** | Use Case 1 – Producer Product Listing and Inventory Management |
| **Backlog item** | Sprint 3: *Model consistency and Task 2 readiness* (lead: Omar Younes, M1; all members) |
| **Checked** | 30 November 2026, against `main` and the integration candidate `review/task1-integration-evidence-20261124` (PR #64); re-checked on `main` on 7 December 2026, after PR #64 and the M3 Sprint 3 changes |
| **Related** | [traceability.md](traceability.md) · [lesp-evaluation.md](lesp-evaluation.md) · [case-study-analysis.md](case-study-analysis.md) · [selected-functionalities.md](selected-functionalities.md) |

---

## 1. Summary

**The chain from stakeholder goals to execution holds.** Every i\* actor appears as a BPMN pool or lane. Each Use Case 1 SR goal is a strategic sub-process, each strategic sub-process is expanded by one operational model, and each operational model has an executable process that keeps its gateways and business rules. On `main`, F1 and F2 share one catalogue and both use Tasklist forms for the producer.

**What still needs attention:** member names are written in more than one form across documents (I-13), which is a group decision rather than a modelling issue.

Everything else is either documented or a small naming fix. Section 4 lists every issue with an owner. Section 5 sets out what Task 2 can reuse.

## 2. Method

1. **Model elements were extracted automatically.** Every element name, gateway condition, message, timer, form, job type and called process was pulled from every `.bpmn` file, and both piStar models (`sd-model.txt`, `sr-model.txt`) were read.
2. **Each level was compared with the one above it:** i\* SD/SR → strategic BPMN → operational BPMN → executable BPMN → implementation (workers and services) → test evidence.
3. **Each result was checked against [traceability.md](traceability.md).** A difference counts as consistent (◐) only if it is documented there.
4. **The tests were run:** 53 Python tests pass on `main`; the F1 and F2 process routes, BPMN validation and certification-service tests run in [GitHub Actions](https://github.com/omaryounesss/DAESD/actions/runs/47720210244). Live runs on the UWE cluster are listed in the [evidence register](camunda-documentation/evidence-register.md).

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
| C6 | F2 executable keeps the operational names | ✔ | The lane is *Marketplace Platform* and the event is *Order paid – reduce stock*. Producer forms and message-triggered seasonal updates remain documented refinements. The five F2 message-flow labels were copied into the executable on 7 December, so both levels use the same names. |
| C7 | F1 executable keeps the operational names | ◐ | All tasks, sub-processes and gateways kept; three producer message events became forms (*Submit product details*, *Submit corrected product details*, *Decide on rejected organic claim*), documented in traceability.md The executable labels the certification message flows *Certification verification request* / *result*, after its send task *Request certification verification*; the strategic and operational models use *Certification check request* / *Certification result*. |
| C8 | Strategic message flows reappear in the operational models | ✔ | Certification flows are *Certification check request* / *Certification result* in both the strategic and F1 operational models (I-08). The operational *Product Details* differs from the strategic *Product details* only in capitalisation. |
| C8b | Every operational message flow has a strategic counterpart | ✔ | Sprint 3: strategic flows *Listing outcome and corrections*, *Stock update correction request* and *Stock alerts* added (I-05, I-14) |
| C9 | Operational message flows can be traced to strategic flows | ✔ | Sprint 3: the operational flows with a strategic counterpart are labelled with the strategic name (F1: *Product details*, certification flows; F2: *Stock and season update*, *Stock alerts*, *Order paid*). The rest are identified by their named send tasks and message events (I-07). |
| C10 | Data stores match | ◐ | *Product catalogue* and *Traceability records* at every level (capitalisation differs). F1 adds *Certification Records* as an operational refinement. |
| C11 | The paid-order trigger has the same source at every level | ◐ | The operational Payment Provider pool abstracts the ordering and payment steps. In the executable, checkout captures simulated payment and queues `f2-order-paid` for inventory. See traceability §7, row 2.5. |
| C12 | Notifications use the same channel | ◐ | F2 alerts go to the Notification Service at every level (now a separate simulated receiver with a durable outbox). F1 notifies the producer directly; the reason is given in traceability.md §7 row 2.3 (I-05). |
| C13 | Seasonal behaviour is consistent across levels | ◐ | Operational: timer starts *Season start reached* / *Season end reached*, with no fixed dates (each product's own season dates). Executable: the same two events realised as messages `f2-season-start` / `f2-season-end` from a per-product scheduler, because a BPMN start timer cannot read a product's dates. Same events and names; documented in traceability.md §7 row 2.4 (I-03). |
| C14 | F1 and F2 share one product catalogue | ✔ | F1's *Publish product listing* runs job `f1-publish-product` on the shared worker, writing product, traceability and season schedule to the same store F2 uses. Live evidence: update `omar-update-003` and order `omar-order-008` on an F1-published product. |
| C15 | Producers interact the same way in both functionalities | ✔ | Both use Tasklist forms (F1: `product-listing-form`, `product-correction-form`, `rejected-organic-claim-form`; F2: `f2-stock-update`, `f2-stock-correction`). |
| C16 | Analysis business rules are implemented | ◐ | BR-12 (record each notification outcome; follow up failures): notifications go through a durable outbox that records and retries delivery. No failure path is modelled; treated as a Task 2 enhancement (I-10). |
| C17 | The strategic model is non-executable | ✔ | Sprint 3: all three processes non-executable (I-11) |
| C18 | Supporting documents agree with each other | ✔ | One consistency review, one LESP evaluation and one evidence register; superseded and internal planning documents removed; the i\* README matches traceability (I-12, I-17, I-19). |
| C19 | The repository shows the implementation | ✔ | PR #64 merged into `main` on 7 December 2026 with full history: `camunda/f1`, `camunda/f2`, `services/` and 30 test files (I-04) |
| C20 | Names and conventions are consistent | ◐ | F2 uses `inventory-seasonal-availability`. Member naming differences remain open under I-13. |
| C21 | One executable definition per process | ✔ | `main` has one horizontal checkout (`customer-ordering`) and one canonical set of producer forms in `camunda/f2/forms/`. |
| C22 | Documents are readable and links resolve | ✔ | Encoding damage repaired in seven documents and every internal link checked (I-15, I-20) |

## 4. Issues and fixes

| ID | Severity | Issue | Fix | Owner | Status |
|---|---|---|---|---|---|
| I-13 | Low | Member names written in more than one form (e.g. *Mohamed Abweh* / *Mohamed Alabweh*, *Omar Fathy* / *Omar Abdelaaty*) | Agree one form per member, matching university records, and apply it everywhere | All | Open – group decision |
| I-01 | — | F1 and F2 did not share a catalogue | Shared worker and `f1-publish-product` | M4 | **Fixed** (PR #64) |
| I-02 | — | F1 and F2 used different producer channels | Both use Tasklist forms | M4 | **Fixed** (PR #64) |
| I-09 | — | F2 process ID `Process_0g8kz9d` | Use a meaningful ID such as `inventory-seasonal-availability` | M4 | **Fixed** (PR #64) |
| I-18 | — | Lane renamed *Marketplace operations*; hyphen instead of en dash in *Order paid – reduce stock* | Restore the operational names exactly | M4 | **Fixed** (PR #64) |
| I-16 | — | Ordering demonstration duplicates F2 inventory logic, in two files with one process ID | Keep one file. Better: the ordering process sends `f2-order-paid` to the existing F2 process instead of copying it. Do not call it "F2": it is a Use Case 2 test harness. | M4 | **Fixed** (PR #64) |
| I-11 | — | Strategic process marked executable | Executable switched off | M1 | **Fixed** |
| I-14 | — | No strategic flow back to the Producer | Two producer flows added to the strategic model | M1 | **Fixed** |
| I-03 | — | Seasons are modelled as timers but executed as scheduler messages | Documented as an executable refinement (traceability.md §7, row 2.4) | M3, M4 | **Documented** |
| I-06 | — | Operational F2 shows the paid-order confirmation coming from the Payment Provider | Simplification explained in traceability.md §7, row 2.5 | M1, M3 | **Documented** |
| I-05 | — | F1 notifies the producer directly; F2 uses the Notification Service | Strategic flow added; the difference is explained in traceability.md §7, row 2.3 | M1, M3 | **Documented** |
| I-19 | — | Two consistency reviews and two LESP documents | 24 November versions removed; every link points to `model-consistency.md` and `lesp-evaluation.md` | M1 | **Fixed** |
| I-04 | — | Implementation and evidence not on `main` | PR #64 merged with a merge commit, so every author's history is kept | M4, M5 | **Fixed** |
| I-15 | — | Encoding damage in traceability.md, README.md and five other documents | Repaired from the clean originals in Git history | M1 | **Fixed** |
| I-07 | — | Operational message flows carried no labels | Flows with a strategic counterpart labelled with the strategic name (7 December) | M3 | **Fixed** |
| I-21 | — | F2 operational PNG named `inventory-seasonal-availability.bpmn (1).png` | Renamed to `inventory-seasonal-availability.png` | M1 | **Fixed** |
| I-22 | — | Launch scripts hard-coded one member's credentials file location | Scripts read `DAESD_CAMUNDA_CREDENTIALS`, falling back to the previous default; 53 Python tests still pass | M1, M4 | **Fixed** |
| I-20 | — | Moving documents into `docs/camunda-documentation/` broke links | Every internal link updated and checked | M1 | **Fixed** |
| I-17 | — | Stale evidence and internal planning documents | Removed; their evidence is kept in one [evidence register](camunda-documentation/evidence-register.md) and in Git history | M1, M4 | **Fixed** |
| I-08 | — | Certification flow labels differed between the strategic and F1 operational models | Strategic labels aligned with the operational model on 8 December 2026 | M1 | **Fixed** |
| I-12 | — | i\* README contradicted traceability row 1.7 | Row now reads "inside *Manage product listings*; Administrator user tasks in the operational model" (PR #71) | M2 | **Fixed** |
| I-10 | — | No modelled failure path for notifications | The outbox covers BR-12 in the implementation; a modelled failure path is a Task 2 enhancement | M3, M4 | **Deferred to Task 2** |

## 5. Task 2 readiness

### 5.1 Components that carry forward

| Component | Interface | Reuse in Task 2 |
|---|---|---|
| F1 process `product-listing-publication` | Forms `product-listing-form`, `product-correction-form`, `rejected-organic-claim-form` and three certification-review forms; job `f1-publish-product` | Producer listing journey; the forms are replaced by the Task 2 producer interface |
| F2 process `inventory-seasonal-availability` | Producer and review forms plus paid-order and seasonal message starts | Inventory deducts once per business order ID and routes stock notifications. |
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

1. **A hosted catalogue service:** the shared SQLite file works for one worker on one machine; Task 2 needs a service with authenticated, per-producer access.
2. **A producer interface** that replaces Tasklist forms while keeping the same form fields and process variables.
3. **Real notification delivery** behind the existing outbox, with a modelled failure path (I-10).

## 6. Keeping this current

Re-run this check after every merge into `main`. A check moves to ✔ only when the fix is merged and the linked artefact is updated in the same pull request.
