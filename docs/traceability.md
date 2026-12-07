# Traceability: i* → Strategic BPMN → Operational BPMN → Camunda

| | |
|---|---|
| **Project** | Online Food Marketplace - UFCFTR-30-3, Assessment Task 1 |
| **Use case** | Use Case 1 - Producer Product Listing and Inventory Management |
| **Backlog item** | E3-06 (lead: Omar Younes, with Mohamed Alabweh and Zaineldin Sharaf) |
| **Sprint** | 3 |
| **Status** | Draft. The i\* column is complete (Mohamed Alabweh). The strategic BPMN column has been checked against `strategic-marketplace.bpmn` (Omar Younes, see section 5). The operational BPMN names for Functionality 1 have been confirmed against the completed model (Zaineldin Sharaf, M3); Functionality 2 operational BPMN design is completed and mapped (Zaineldin Sharaf, M3). The Camunda column for Functionality 1 has been confirmed against the executable process (Omar Abdelaaty, M4, see section 5); Functionality 2 Camunda mappings are updated against the executable files on main (7 December 2026). The M3 operational-model review accepts rows 2.3–2.5; final group-level readiness remains separate. |
| **Related artefacts** | [case-study-analysis.md](case-study-analysis.md) · [selected-functionalities.md](selected-functionalities.md) · [i\* models](../models/i-star/) · [strategic BPMN](../models/strategic-bpmn/) · [operational BPMN models](../models/operational-bpmn/)|

---

## 1. Purpose

The brief asks for a clear progression: **i\* SD/SR → strategic BPMN → operational BPMN → Camunda**. This table shows how each stakeholder need in our analysis is carried through every level, so any element can be traced back to why it exists and forward to where it is implemented.


## 2. How to read the tables

- **Need** is the stakeholder dependency or tension from the case-study analysis (§3.3, §3.4).
- **i\*** names the element in the SD or SR model ([models/i-star](../models/i-star/)).
- **Strategic BPMN** names the element in `strategic-marketplace.bpmn`.
- **Operational BPMN** and **Camunda** identify planned or completed elements, depending on their development status, based on the agreed scope in `selected-functionalities.md`.
- **Rule** is the business rule from §5 of the case-study analysis.



## 3. Functionality 1: Product listing, validation and publication

| # | Need (analysis) | i\* (SD / SR) | Strategic BPMN | Operational BPMN (design completed) | Camunda (built) | Rule |
|---|---|---|---|---|---|---|
| 1.1 | Producer depends on Platform for *Product published* (§3.3) | SD dependency *Product published*; SR goal **Product published**, achieved by task **Process product listing** | Sub-process *Manage product listings*; start event *Product details received* | Process **Product listing, validation and publication**; end event **Product listing published successfully** | Process `product-listing-publication` (**Product listing, validation and publication**), the operational model made executable; end event **Product listing published successfully** | BR-01 |
| 1.2 | Platform depends on Producer for *Product details* (§3.3) | SD/SR dependency *Product details*; SR task **Submit product details** (Producer) | Message flow *Product details* (Producer → Platform) | Producer pool → message start event **Product details received** | User task **Submit product details** with Form `product-listing-form` (producer, name, description, category, price, quantity, season start and end, origin, harvest date, best-before, allergens, organic claim, certification reference) | BR-01 |
| 1.3 | Accurate product information | SR task **Validate product details** → helps *Accurate product information* | Inside *Manage product listings* | Expanded subprocess **Validate product details** (six service tasks); gateway **Product details valid?** | Sub-process **Validate product details** with six script tasks adding to `validationErrors`; gateway **Product details valid?** on `productDetailsValid` | BR-01 |
| 1.4 | Producer depends on Platform for *Easy listing process* (§3.3); tension: list quickly vs complete data (§3.4) | SD/SR dependency *Easy listing process* (quality) | - (design quality, not a strategic element) | **Request product corrections** → **Corrected product details received** → revalidation | **Request product corrections** → user task **Submit corrected product details** (Form `product-correction-form` lists every error in `validationErrors`) → revalidation | BR-01, BR-03 |
| 1.5 | Platform depends on certification service for *Organic claims verified* (§3.3) | SD/SR dependency *Organic claims verified*; SR goal **Organic claim verified**, task **Check with certification service** | Message flows *Certification check request* / *Certification result* (Organic Certification Service pool) | **Organic claim made?** → **Request certification verification** → **Certification verified?** | **Organic claim made?** (`organicClaimMade`) → send task **Request certification verification** (job type `request-certification-verification`, handled by the simulated certification service built by Mohamed Hamdy, M5) → message **Certification result received** (`certification-result`, correlated on `listingId`) → **Certification verified?** (`certificationVerified`) | BR-02 |
| 1.6 | Customer depends on Platform for *Honest (verified) organic claims* (§3.3) | SD/SR dependency *Honest (verified) organic claims* → quality **Trustworthy organic labelling** | - | Rejected claim → **Remove organic claim?** → remove claim or **Withhold listing** | User task **Decide on rejected organic claim** (Form `rejected-organic-claim-form`) → **Remove organic claim?** (`removeOrganicClaim`) → **Remove organic claim from listing** or **Withhold listing** | BR-02 |
| 1.7 | Tension: waiting for an unavailable service protects trust but delays sales (§3.4) | SR task **Request manual review** (helps *Trustworthy organic labelling*, hurts *Fast listing*); SD/SR dependency *Flag unverified listings for review* (Administrator) | Inside *Manage product listings* (no separate strategic element; the manual review is operational detail, carried out by a role from the *Marketplace Administrator* lane) | **Certification response timeout** → retry gateway → subprocess **Manually review certification**; boundary timer **Manual review deadline exceeded** | Timer **Certification response timeout** (30 s) → **Record certification timeout** (`certificationAttempts`) → **Retry attempts remaining?** (fewer than 3) → sub-process **Manually review certification** (three Administrator user tasks with Forms) → **Organic evidence verified?** (`manualCertificationVerified`); non-interrupting boundary timer **Manual review deadline exceeded** (24 h) → **Flag manual review as overdue** | BR-03 |
| 1.8 | Product stored for customers and traceability | SR task **Save product to catalogue**, resource **Product catalogue** | Data stores *Product catalogue* and *Traceability records* | **Save product to catalogue** → **Record product traceability** → **Publish product listing**; catalogue and traceability data stores | **Save product to catalogue** (`catalogueEntry`) → call activity **Record product traceability** (process `record_product_traceability`, producing `traceabilityRecord` with origin, harvest, best-before, allergens and certification) → **Publish product listing** (`listingStatus` = Published) | BR-01, BR-10 |


## 4. Functionality 2: Inventory and seasonal availability management

| # | Need (analysis) | i\* (SD / SR) | Strategic BPMN | Operational BPMN (design completed) | Camunda (built) | Rule |
|---|---|---|---|---|---|---|
| 2.1 | Customers must only see products they can buy | SR goal **Availability kept accurate**, achieved by task **Update availability automatically** | Sub-process *Manage inventory and availability*; end event *Stock status updated* | Process **Inventory and seasonal availability management**; gateway **Update valid?**; stock and season availability checks; end event **Stock status updated** | Process `inventory-seasonal-availability` (**F2 Inventory and Seasonal Availability**); **Update valid?**, **Stock at zero?**, **Within season?** and **Low stock?** gateways; `f2-save-update`, `f2-available` and `f2-unavailable` jobs maintain the shared catalogue. Availability requires positive stock and an inclusive valid season. End: **Stock status updated**. | BR-04, BR-05 |
| 2.2 | Platform depends on Producer for *Up-to-date stock and season data* (§3.3) | SD/SR dependency *Up-to-date stock and season data*; SR goal **Stock kept accurate** (Producer); task **Read stock and season updates** (Platform); invalid updates: SR task **Reject invalid stock update** | Message flow *Stock and season update*; start event *Stock or season update received* | Producer message flow → message start event **Stock or season update received** → expanded subprocess **Validate stock and season update** (stock quantity and seasonal date validation) → gateway **Update valid?**; valid updates proceed to **Save updated stock and season dates** | **Producer starts inventory update** → **Load catalogue products** (`f2-prepare-update`) → **Update stock and seasonal availability** (`f2-stock-update` form). Optional external start message `f2-stock-update`. Validation jobs `f2-validate-quantity` / `f2-validate-season`; valid updates use `f2-save-update`. Invalid updates use **Request stock update corrections** (`f2-request-correction`) → **Correct stock and seasonal availability** (`f2-stock-correction` form); repeated failures lead to **Review invalid stock update** (`f2-inventory-review` form), allowance/rejection or interrupting `PT48H` timeout. Form variables: `productId`, `quantity`, `availableFrom`, `availableUntil`. | BR-04, BR-05 |
| 2.3 | Tension: producers also sell offline, so stock drifts (§3.4) | SR tasks **Make unavailable at zero stock** and **Send low-stock notification** (both help *Accurate availability*; the notification depends on the Notification service); Producer trade-off *Update after each sale* vs *Update stock weekly* | Inside *Manage inventory and availability* | Gateway **Stock at zero?** → service task **Make unavailable at zero stock** → send task **Send out-of-stock notification**; non-zero stock proceeds to seasonal availability checks | **Stock at zero?** → **Make unavailable at zero stock** (`f2-unavailable`) → **Send out-of-stock notification** (`f2-notify-zero`); **Low stock?** → **Send low-stock notification** (`f2-notify-low`). Equivalent post-sale branches use the same job types. The worker durably queues notifications; a separate simulated HTTP service records deduplicated receipts. | BR-04 |
| 2.4 | Restocked products only sold in season | SR task **Check season dates** (helps *Accurate availability*) | Inside *Manage inventory and availability* | Gateway **Within season?** → **Make product available** or **Make unavailable outside season**; timer start events **Season start reached** and **Season end reached** automatically update availability; season-start workflow calls **Check product stock status** | **Within season?** → `f2-available` / `f2-unavailable`. **Season start reached** and **Season end reached** are message starts (`f2-season-start`, `f2-season-end`) driven by the durable per-product scheduler, replacing fixed timer starts. **Check product stock status** calls `check_product_stock_status`, which retrieves quantity via `f2-retrieve-stock`. End boundary is midnight UTC after inclusive `availableUntil`; stale schedule versions are rejected. | BR-05 |
| 2.5 | A paid order reduces stock (analysis §6, link 2) | SR task **Reduce stock by purchased quantity** (Platform, part of *Update availability automatically*; helps *Accurate availability*) | Data association *Process orders and payments* → *Product catalogue* (added under G2); Task 2 integration point | Message start event **Order paid - reduce stock** (E2-07) → **Reduce stock by purchased quantity** → stock and seasonal availability checks → low-stock/out-of-stock notifications where applicable → **Save updated stock and availability** → end event **Stock reduced and availability updated** | Message `f2-order-paid` starts **Order paid – reduce stock** with `productId`, `orderId`, `purchasedQuantity`. **Reduce stock by purchased quantity** (`f2-reduce-stock`) consumes the reservation and deduplicates by order ID; stock/season gateways and notifications follow; **Save updated stock and availability** (`f2-save-final`) → **Stock reduced and availability updated**. Separate `customer-ordering` process validates stock/season, authorizes simulated payment, reserves, captures and queues the message; forms `f2-place-order`, `f2-demo-payment`, `f2-order-result`. Declines/insufficient stock do not deduct stock. | BR-04 |

## 5. Gaps to close

Checking the levels against each other found these gaps. Each has an owner and a status.

| # | Gap | Where | Action | Owner | Status |
|---|---|---|---|---|---|
| G1 | The agreed F2 additions (low-stock alert via the notification service, rejected stock updates, "order paid - reduce stock" message start) are not yet in the i\* SR model. | i\* SR | Add a task *Send low-stock alert* depending on the Notification service, a task *Reject invalid update* to the Platform, and *Order paid - reduce stock* (row 2.5). | Mohamed Alabweh | Done: the SR model now has **Reduce stock by purchased quantity**, **Send low-stock notification** (depending on the Notification service for *Reliable delivery of confirmations and alerts*) and **Reject invalid stock update**, each helping *Accurate availability* (PR #58). |
| G2 | In the strategic BPMN, *Process orders and payments* only read the *Product catalogue*; nothing showed a paid order reducing stock. | Strategic BPMN | Added a write data association from *Process orders and payments* to *Product catalogue*, and recorded it as the Task 2 integration point (row 2.5). | Omar Younes | Done |
| G3 | Operational task names are planned, not built. | Operational BPMN | Use the names in sections 3 and 4, or report changes so i\* can match. | Zaineldin Sharaf | Done - F1 and F2 operational BPMN models completed and mapped to sections 3 and 4. |
| G4 | Camunda element names and variables are planned, not built. | Camunda | Use the names in sections 3 and 4 for tasks, Forms and variables. | Omar Abdelaaty | Implementation complete - F1 and F2 built and mapped in sections 3 and 4. M3 accepted rows 2.3–2.5 on 7 December; final group review remains separate. |
| G5 | The certification-service fallback was worded differently in two documents ("retry, then administrator" vs "manual review or listing without the organic claim"). | Analysis / functionalities | Agreed fallback: **timed retry; if the service remains unavailable, escalate to the Administrator through the subprocess *Manually review certification***. The product is never published as organic without verification. Both documents use the agreed fallback approach. | Omar Younes, Zaineldin Sharaf | Agreed |
| G6 | The Sprint 3 consistency review found inconsistencies between levels that this table alone does not show (ordering copy, notification channel, certification flow names, executable refinements such as scheduler-driven season events). | All levels | Tracked with owners in [model-consistency.md](model-consistency.md) §4. | Omar Younes (lead), all | Open |

#

### Strategic BPMN check (Omar Younes)

Every strategic BPMN element named in sections 3 and 4 was checked against `strategic-marketplace.bpmn`. Each one exists with exactly the name used here:

- **Sub-processes:** *Manage product listings*, *Manage inventory and availability*, *Process orders and payments*
- **Events:** *Product details received*, *Stock or season update received*, *Stock status updated*
- **Message flows:** *Product details*, *Stock and season update*, *Certification check request*, *Certification result*
- **Data stores:** *Product catalogue*, *Traceability records*

One correction was made. Row 1.7 previously pointed to the Administrator lane, but the strategic model has no review element there, so the row now states that manual review is operational detail inside *Manage product listings*.


#

### Operational BPMN check (Zaineldin Sharaf)

Functionality 1 and Functionality 2 have been completed and their elements mapped to Sections 3 and 4. The operational BPMN models expand the strategic sub-processes *Manage product listings* and *Manage inventory and availability*.

**Functionality 1 - Product listing, validation and publication**

- **Process:** *Product listing, validation and publication*
- **Participants:** Producer, Marketplace Platform, Marketplace Administrator, Organic Certification Service
- **Sub-processes:** *Validate product details*, *Manually review certification*
- **Key gateways:** *Product details valid?*, *Organic claim made?*, *Certification verified?*, *Retry attempts remaining?*
- **Events:** *Product details received*, *Certification response timeout*, *Manual review deadline exceeded*
- **Data stores:** *Product Catalogue*, *Certification Records*, *Traceability Records*

The operational model adds detailed validation, certification retries, manual review and exception handling beyond the strategic BPMN.

One naming difference was resolved: row 1.7 originally referenced *Review unverified listing*, which is represented by the expanded sub-process *Manually review certification*.

**Functionality 2 - Inventory and seasonal availability management**

- **Process:** *Inventory and seasonal availability management*
- **Participants:** Producer, Marketplace Platform, Marketplace Administrator, Notification Service, Payment Provider
- **Sub-process:** *Validate stock and season update*
- **Reusable process:** *check_product_stock_status*, referenced through the call activity *Check product stock status*
- **Key gateways:** *Update valid?*, *Correction attempts exceeded?*, *Allow another correction?*, *Stock at zero?*, *Within season?*, *Low stock?*, *Stock available?*
- **Events:** *Stock or season update received*, *Corrected stock update received*, *Review deadline exceeded*, *Season start reached*, *Season end reached*, *Order paid - reduce stock*
- **Data store:** *Product Catalogue*
- **Exception handling:** Invalid stock updates, correction attempts, administrative review, 48-hour review timeout, low-stock and out-of-stock notifications
- **Seasonal automation:** Timer-triggered season-start and season-end workflows automatically update product availability
- **Order integration:** Message-triggered stock reduction following a successful order, without modelling the ordering or payment process itself

The operational model expands the strategic sub-process *Manage inventory and availability* with validation, correction loops, exception handling, automatic seasonal changes, stock notifications and the ordering integration point.

The reusable stock-checking process is documented separately in `models/operational-bpmn/functionality-2/check-product-stock-status.bpmn`.

**Status:** Functionality 1 and Functionality 2 operational BPMN designs completed and mapped. Executable Camunda implementation remains a separate group activity.

#

### Sprint 3 — Operational Model Consistency Review (Zaineldin Sharaf)

The operational BPMN models for Functionality 1 and Functionality 2 have been reviewed against the intended business behaviour and the executable integration refinements documented in Section 7.

The review focuses on maintaining semantic consistency between modelling levels, preserving the agreed functional scope and ensuring that implementation-level refinements remain consistent with the original operational designs.

**Review of executable integration supplement**

| Traceability Row | Review Area | Operational Model Author Assessment |
|---|---|---|
| 2.3 | Notification responsibilities | Consistent with the intended distinction between producer-facing listing communication in F1 and dedicated stock-related notifications in F2. |
| 2.4 | Seasonal availability automation | Consistent with the intended automatic availability changes at the beginning and end of a product's seasonal availability period. |
| 2.5 | Ordering and inventory integration | Consistent with the intended message-triggered stock reduction workflow and the separation between inventory management and customer ordering responsibilities. |

**Notification channel consistency**

The direct producer communication represented in Functionality 1 and the separate Notification Service represented in Functionality 2 serve different operational purposes.

Functionality 1 communicates information associated with the listing lifecycle, including correction requests, certification decisions and publication outcomes.

Functionality 2 generates stock-related alerts in response to inventory conditions without requiring a producer response within the same process instance.

The distinction is therefore consistent with the communication responsibilities represented in the operational models.

**Seasonal automation consistency**

The original operational BPMN represents seasonal availability changes through the timer start events *Season start reached* and *Season end reached*.

The scheduler-driven mechanism described in Section 7 represents an implementation-level refinement of these operational triggers.

The intended business behaviour remains consistent:

- Products become available at the beginning of their season when stock is greater than zero.
- Products become unavailable when their seasonal availability period ends.
- Seasonal availability changes do not depend on a producer submitting another stock update.

Although the technical mechanism differs from the original operational representation, the documented business outcomes remain consistent.

**Ordering integration consistency**

The operational message start event *Order paid – reduce stock* establishes the integration boundary between inventory management and the strategic subprocess *Process orders and payments*.

The Payment Provider pool represents an abstraction of the external interaction associated with a successful order.

The executable integration described in Section 7 introduces further detail regarding order identification, stock reservation and stock deduction.

These refinements support the intended inventory management behaviour without requiring the complete ordering and payment workflow to be incorporated into the original UC1 operational model.

**Consistency across modelling levels**

The operational BPMN models expand the strategic subprocesses *Manage product listings* and *Manage inventory and availability* through detailed validation activities, decision gateways, correction loops, exception handling and external service interactions.

Differences in modelling detail are expected because each modelling level serves a different purpose within the enterprise development process.

The operational models establish the intended business behaviour, while the executable Camunda implementation introduces the technical mechanisms required to realise that behaviour.

Consistency is therefore assessed through the preservation of business responsibilities, process outcomes and integration boundaries, rather than requiring identical representations at every modelling level.

**Supporting operational documentation**

The operational BPMN documentation has been extended during Sprint 3 to provide additional evidence of design rationale, model validation and integration readiness.

| Document | Contribution |
|---|---|
| [Operational BPMN README](../models/operational-bpmn/README.md) | Process descriptions, participant responsibilities, design rationale and integration boundaries |
| [Operational Model Validation](../models/operational-bpmn/operational-model-validation.md) | Static inspection and scenario-based validation of operational process paths |
| [Operational Design Decisions](../models/operational-bpmn/operational-design-decisions.md) | Technical justification of BPMN modelling techniques and alternative approaches |
| [Design Evaluation and Future Development](../models/operational-bpmn/design-evaluation-and-future-development.md) | Evaluation of operational designs and opportunities for subsequent marketplace development |

These documents complement the existing traceability mappings by providing additional evidence of the reasoning, validation and evaluation associated with the operational modelling contribution.

**Review outcome**

The explanations provided in Section 7, specifically rows 2.3, 2.4 and 2.5, are accepted from the operational BPMN design perspective.

The documented implementation refinements are consistent with the intended business outcomes and integration boundaries of the original operational models.

No further changes to the operational process logic are considered necessary in response to these three reviewed items.

**Operational model author review status:** Complete — accepted from the M3 design perspective (7 December 2026).

This acceptance concerns semantic consistency and intended operational behaviour. Executable testing, deployment verification and final group-level readiness remain separate review activities.


#

### Camunda check (Omar Abdelaaty)

Functionality 1 has been built and its elements mapped to section 3. The executable process `camunda/f1/processes/product-listing-publication.bpmn` is the operational model above made executable: it keeps the same participants, lanes, element names, data stores and gateway conditions, and adds the Camunda implementation (Forms, scripts, the certification job and message, timers).

Names that differ from the operational model, because the Producer interacts through Camunda Tasklist rather than by message:

- Message start event *Product details received* → start event *Producer starts listing* followed by user task **Submit product details**
- Message event *Corrected product details received* → user task **Submit corrected product details**
- Message event *Producer decision received* → user task **Decide on rejected organic claim**

Variables, Forms and the full element-by-element mapping: [camunda-variables.md](camunda-documentation/camunda-variables.md). Every route in section 3 is covered by automated tests in `tests/camunda-f1`.

**Status:** Functionality 1 built and mapped. Functionality 2 built and mapped in section 4; see section 7 for integration evidence.



## 6. Keeping this table current

Update this table whenever a name changes at any level, in the same pull request as the change. Before each sprint review, check every row has a real element in every column.

## 7. Executable integration supplement

Reviewed against [PR #64 at ee8298c](https://github.com/omaryounesss/DAESD/commit/ee8298c61c9dbe7efd420f9133b46eded6608a00). The original integration review is supplemented by the executable files on main and the recorded 7 December 2026 checkout rehearsal.

The source-model columns above retain their authors' operational terminology. The following records implementation. The M3 operational-design acceptance of rows 2.3–2.5 is documented above; it does not establish final group-level readiness.

| Row | Current executable evidence |
| --- | --- |
| 1.8 | `camunda/f1/processes/product-listing-publication.bpmn`: `Task_PublishListing` uses `f1-publish-product`; shared worker persists product and traceability before notification. Python publication/restart/deduplication checks cover the database boundary. |
| 2.1 | `inventory-seasonal-availability`, original validation and availability branches; stock and inclusive season rules enforced by the shared worker. |
| 2.2 | Native submission `Task_SubmitStockUpdate`, correction `Event_0pab392`, administrator `Activity_07qa1zf`; three deployment-bound forms. Form outputs exclude counters and validation flags. Obsolete incoming correction message flow removed. |
| 2.3 | Low/zero-stock send jobs persist an outbox event, then a separate local HTTP Notification Service accepts idempotent simulated receipts. No email/SMS claim. Channel difference: F1 messages the Producer directly because those messages are steps in the listing dialogue (corrections, claim decision, outcome); F2 stock alerts are one-way notifications, so they go through the Notification Service. |
| 2.4 | Existing seasonal routes use `f2-season-start`/`f2-season-end`, emitted by a durable per-product scheduler. End fires after the inclusive last date. Stale versions are rejected. |
| 2.5 | The operational Payment Provider pool abstracts the strategic *Process orders and payments* route. Executable `customer-ordering` reserves units, captures simulated payment and queues `f2-order-paid` with `productId`, `orderId` and `purchasedQuantity`. F2 starts at *Order paid – reduce stock*, consumes the reservation and deducts once per order ID. Its existing branches update availability and send low/zero-stock notifications. A reservation conflict voids authorization. |

Executable lane `Marketplace Platform` includes form tasks and automated services; Tasklist itself is not a responsible actor. Administrator review remains separate. No producer ownership/authentication is implied by the lane or dropdown.

See [F2 mapping](camunda-documentation/f2-tasklist-refinement.md), [November live evidence](camunda-documentation/f2-tasklist-live-validation-2026-11-24.md), [F1 evidence provenance](camunda-documentation/f1-testing-correction.md) and [demonstration guide](camunda-documentation/task1-demo-guide.md). Operational source files are unchanged; AI assistance and the final executable refinements require truthful acknowledgement and group review.

### F2 executable verification — 7 December 2026

| Traceability rows | Recorded verification | Evidence |
| --- | --- | --- |
| 2.1, 2.3, 2.5 | Successful purchase of 3 units left 1; low-stock receipt recorded. | Instance `4503599684666287` |
| 2.5 | Declined payment left stock at 1. | Instance `4503599684666617` |
| 2.1, 2.5 | Request for 2 units when 1 remained was rejected; stock unchanged. | Instance `6755399498345651` |
| 2.1, 2.3, 2.5 | Last-item purchase left stock at 0; out-of-stock receipt recorded. | Instance `2251799872105709` |
| 2.2, 2.4 | Native correction/review and seasonal message routes are documented in the November evidence; the December checkout rehearsal does not independently repeat these routes. | [November F2 live validation](camunda-documentation/f2-tasklist-live-validation-2026-11-24.md) |

All four checkout instances are recorded as completed in the [7 December checkout evidence](evidence/2026-12-07-f2-checkout.json), with an overall PASS result and simulated payment/notification receipts. These are not real financial transactions or human notification delivery.

Executable sources: [inventory BPMN](../camunda/f2/processes/inventory-seasonal-availability.bpmn), [stock-status BPMN](../camunda/f2/processes/check-product-stock-status.bpmn), [checkout BPMN](../camunda/f2/processes/place-order-horizontal.bpmn), [forms](../camunda/f2/forms/), [inventory worker and services](../services/inventory-service/), [tests](../tests/).
