
# Operational BPMN Validation — Scenario-Based Walkthroughs

| Field | Details |
|---|---|
| Module | Distributed and Enterprise Software Development (UFCFTR-30-3) |
| Project | Bristol Regional Food Network — Online Food Marketplace |
| Use Case | UC1 — Producer Product Listing and Inventory Management |
| Contributor | Zaineldin Sharaf (Member 3) |
| Sprint | 3 |
| Validation Method | Static model inspection and scenario-based walkthroughs |
| Review Date | 7 December 2026 |

## 1. Purpose

This document records the design-level validation of the operational BPMN models developed for Functionality 1 and Functionality 2.

The purpose is to establish whether the operational models represent the intended business behaviour, including successful workflows, alternative decisions, exception handling, external service interactions and reusable processes.

The validation focuses on the original operational BPMN designs rather than the separate executable Camunda implementation.

## 2. Models Reviewed

| BPMN File | Purpose |
|---|---|
| `product-listing.bpmn` | Product listing, validation and publication |
| `record_product_traceability.bpmn` | Reusable product traceability process |
| `inventory-seasonal-availability.bpmn` | Inventory and seasonal availability management |
| `check-product-stock-status.bpmn` | Reusable stock status checking process |

All four BPMN definitions were inspected as part of the design-level review.

## 3. Validation Methodology

Scenario-based walkthroughs were conducted through static inspection of the BPMN definitions.

For each scenario, the relevant starting event, activities, sequence flows, gateway decisions and resulting process paths were examined against the intended operational behaviour.

The review considered:

- Connectivity between activities and events.
- Representation of alternative gateway outcomes.
- Correction and retry loops.
- Administrative intervention and exception handling.
- External participant communication.
- Timer-triggered behaviour.
- Reusable process references.
- Data store associations.
- Consistency with the intended business requirements.

A result of **Confirmed** indicates that the expected operational behaviour is represented by the inspected BPMN elements and their connections.

It does not indicate that service tasks, database operations, gateway expressions or external integrations have been successfully executed.

The review was supported by AI-assisted inspection of the BPMN XML definitions.

## 4. Functionality 1 — Product Listing, Validation and Publication

### 4.1 Product Submission and Validation

| Scenario | Observed Model Behaviour | Result |
|---|---|---|
| Valid non-organic product submitted | Product details are validated before the organic claim gateway directs the listing towards publication | Confirmed |
| Invalid product information submitted | The negative branch of `Product details valid?` leads to `Request product corrections` | Confirmed |
| Corrected product information received | `Corrected product details received` reconnects to the validation subprocess | Confirmed |

The expanded validation subprocess contains separate activities for mandatory fields, price and stock quantity, seasonal availability, origin and harvest information, allergen and date information, and organic certification details.

The subprocess documentation establishes that the overall validation result depends on the successful completion of the required checks.

### 4.2 Organic Certification Verification

| Scenario | Observed Model Behaviour | Result |
|---|---|---|
| Product contains an organic claim | The positive branch of `Organic claim made?` leads to certification verification | Confirmed |
| Organic certification successfully verified | `Record verified organic status` leads towards publication | Confirmed |
| Organic certification rejected | The listing is flagged and the producer is notified of the rejected claim | Confirmed |
| Producer removes the rejected organic claim | `Remove organic claim from listing` reconnects to the publication workflow | Confirmed |
| Producer retains the rejected organic claim | `Withhold listing` leads to producer notification and the withheld listing outcome | Confirmed |

These paths represent the requirement that products should not be published with unverified organic claims.

The producer retains the opportunity to proceed with publication by removing a rejected organic claim.

### 4.3 External Service Timeout and Administrative Review

| Scenario | Observed Model Behaviour | Result |
|---|---|---|
| Certification service response timeout | `Certification response timeout` leads to `Record certification timeout` and the retry gateway | Confirmed |
| Further verification attempts permitted | The positive branch of `Retry attempts remaining?` returns to certification verification | Confirmed |
| Maximum certification requests reached | The negative retry branch leads to manual certification review | Confirmed |
| Administrator approves certification | `Record manually verified certification` reconnects to publication | Confirmed |
| Administrator rejects certification | The negative branch of `Organic evidence verified?` leads to withholding the listing | Confirmed |
| Administrative review exceeds its deadline | The non-interrupting boundary timer leads to `Flag manual review as overdue` and `Escalation recorded` | Confirmed |

The certification retry gateway contains documented conditions based on a maximum of three requests, including the initial request and two retries.

The manual review subprocess contains a non-interrupting boundary timer with a specified duration of 24 hours.

This represents escalation of an overdue review while allowing the original administrative review to continue.

### 4.4 Publication and Traceability

| Scenario | Observed Model Behaviour | Result |
|---|---|---|
| Approved product proceeds to publication | `Prepare validated product for publication` leads to `Save product to catalogue` | Confirmed |
| Product traceability is recorded | `Record product traceability` appears between catalogue saving and publication | Confirmed |
| Product listing successfully published | `Publish product listing` leads to producer notification and the successful publication end event | Confirmed |

The publication sequence establishes the intended relationship between validated product information, catalogue registration, traceability recording and publication.

## 5. Functionality 2 — Inventory and Seasonal Availability Management

### 5.1 Stock Update Validation

| Scenario | Observed Model Behaviour | Result |
|---|---|---|
| Valid stock or seasonal update submitted | The positive branch of `Update valid?` leads to `Save updated stock and season dates` | Confirmed |
| Invalid update submitted | The negative validation branch leads to the correction attempt gateway | Confirmed |
| Correction attempts remain available | The process requests corrected stock information from the producer | Confirmed |
| Corrected update received | `Corrected stock update received` reconnects to the validation subprocess | Confirmed |
| Correction attempt limit reached | `Correction attempts exceeded?` leads to `Review invalid stock update` | Confirmed |
| Administrator permits another correction | The positive branch of `Allow another correction?` reconnects to the correction workflow | Confirmed |
| Administrator rejects the update | The negative branch leads to `Stock update rejected` | Confirmed |
| Administrative review exceeds its deadline | The interrupting boundary timer leads to `Stock update review timed out` | Confirmed |

The validation subprocess separates stock quantity validation from seasonal availability date validation.

The correction gateway documentation specifies administrative escalation following three invalid submissions.

The administrative review boundary event documents a 48-hour deadline and represents an interrupting timeout.

### 5.2 Stock and Availability Management

| Scenario | Observed Model Behaviour | Result |
|---|---|---|
| Stock quantity reaches zero | `Stock at zero?` leads to `Make unavailable at zero stock` | Confirmed |
| Product becomes out of stock | `Send out-of-stock notification` follows the unavailability activity | Confirmed |
| Positive stock within season | The positive branch of `Within season?` leads to `Make product available` | Confirmed |
| Positive stock outside season | The negative seasonal branch leads to `Make unavailable outside season` | Confirmed |
| Remaining stock falls below the low-stock threshold | The positive branch of `Low stock?` leads to `Send low-stock notification` | Confirmed |
| Remaining stock does not require a low-stock notification | The negative branch bypasses the notification activity | Confirmed |

The operational model distinguishes between stock availability and seasonal eligibility.

The low-stock gateway documentation specifies that the remaining quantity must be greater than zero and below the configured threshold.

Zero stock is therefore treated separately from low stock in the documented stock-update behaviour.

### 5.3 Automatic Seasonal Availability

| Scenario | Observed Model Behaviour | Result |
|---|---|---|
| Product season begins with available stock | `Season start reached` invokes the stock-checking process before enabling availability | Confirmed |
| Product season begins without available stock | The negative branch of `Stock available?` leads to `Keep product unavailable` | Confirmed |
| Product season ends | `Season end reached` leads to `Make product unavailable at season end` | Confirmed |

The season-start workflow establishes that seasonal eligibility alone is insufficient to make a product available.

The current stock quantity must also be considered.

The season-end workflow represents product unavailability regardless of the remaining stock quantity.

### 5.4 Stock Reduction Following Successful Orders

| Scenario | Observed Model Behaviour | Result |
|---|---|---|
| Successful order triggers stock reduction | `Order paid – reduce stock` leads to `Reduce stock by purchased quantity` | Confirmed |
| Order reduces stock to zero | The zero-stock branch leads to `Make product unavailable after sale` | Confirmed |
| Product becomes out of stock following an order | `Send out-of-stock notification after sale` follows the unavailability activity | Confirmed |
| Positive stock remains within season | The seasonal gateway leads to `Keep product available after sale` | Confirmed |
| Positive stock remains outside season | The seasonal gateway leads to `Keep product unavailable outside season` | Confirmed |
| Remaining stock requires a low-stock notification | The positive low-stock branch leads to `Send low-stock notification after sale` | Confirmed |
| Remaining stock does not require a low-stock notification | The negative branch bypasses the notification activity | Confirmed |
| Stock reduction workflow completes | The final merged path leads to `Save updated stock and availability` and the completion event | Confirmed |

The stock reduction workflow represents the inventory management response to a successful order.

The message start event documentation explicitly establishes that the ordering and payment processes themselves remain outside the operational scope of this model.

## 6. Reusable Process Validation

### 6.1 Product Traceability Process

The product listing workflow contains the call activity `Record product traceability`, which references the separate traceability process.

| Validation Check | Observed Model Behaviour | Result |
|---|---|---|
| Reusable process reference | The call activity identifies `record_product_traceability` | Confirmed |
| Traceability recording activity | The reusable process contains `Save traceability record` | Confirmed |
| Traceability data association | The recording activity has an output association with `Traceability Records` | Confirmed |
| Process completion | The recording activity leads to `Traceability record saved` | Confirmed |

This structure separates traceability recording from the main publication workflow while maintaining the intended relationship between both processes.

### 6.2 Stock Status Checking Process

The season-start workflow contains the call activity `Check product stock status`, which references the separate stock-checking process.

| Validation Check | Observed Model Behaviour | Result |
|---|---|---|
| Reusable process reference | The call activity identifies `check_product_stock_status` | Confirmed |
| Stock retrieval activity | The reusable process contains `Retrieve current stock quantity` | Confirmed |
| Product Catalogue dependency | The retrieval activity has an input association with `Product Catalogue` | Confirmed |
| Process completion | The retrieval activity leads to `Stock quantity retrieved` | Confirmed |

This structure separates stock retrieval from the seasonal availability decision and supports reuse of the stock-checking activity.

The process references are confirmed at the design level; runtime resolution and variable mappings require separate executable verification.

## 7. Business Rule Coverage

| Business Rule | Operational Model Evidence |
|---|---|
| BR-01 — Valid product listings | Product validation subprocess and publication workflow |
| BR-02 — Organic certification verification | Certification request, verification gateway and rejected claim handling |
| BR-03 — Certification service exception handling | Response timeout, retry gateway and administrative review |
| BR-04 — Zero-stock products become unavailable | Zero-stock gateways and unavailability activities |
| BR-05 — Restocked products become available within season | Seasonal availability gateways and season-start stock checking |
| BR-10 — Product traceability | Reusable traceability recording process and associated data store |

The reviewed operational paths provide design-level evidence of the representation of these business rules.

Further requirements mapping is maintained within the group's traceability documentation.

## 8. Validation Summary

| Review Area | Checks Confirmed |
|---|---:|
| Functionality 1 | 17 |
| Functionality 2 | 25 |
| Reusable processes | 8 |
| Total | 50 |

All 50 selected design-level checks were confirmed through inspection of the operational BPMN definitions.

The reviewed scenarios demonstrate the representation of successful workflows, alternative outcomes, correction loops, administrative escalation, seasonal automation, notification requests and reusable processes.

No missing operational paths were identified within the selected checks.

This result applies specifically to the scenarios reviewed and does not constitute exhaustive verification of every possible process state.

## 9. Validation Boundaries

The operational models primarily communicate intended business process behaviour.

Consequently, this review establishes the presence and connectivity of relevant BPMN elements rather than successful execution of the underlying software.

For example, the F2 administrative deadline is documented as 48 hours, while executable timer configuration belongs to the implementation layer. Similarly, labelled gateway branches represent intended decisions without independently demonstrating that the corresponding runtime conditions are correctly evaluated.

Actual database persistence, service responses, message correlation, timer execution, transaction management and notification delivery require separate executable validation.

These implementation-level checks are outside the scope of this document and are addressed through the group's executable Camunda development and testing activities.

## 10. Conclusion

The scenario-based review confirms that the selected operational behaviours are represented within the product listing and inventory management BPMN models.

Both functionalities incorporate successful process paths, alternative decisions, exception handling and interactions with external participants.

The reusable traceability and stock-checking processes are also represented and referenced within their respective operational workflows.

The validation provides a documented basis for comparing the intended operational behaviour with the separate executable implementation and supports continued requirements traceability during subsequent marketplace development.

## 11. Related Documentation

- [Operational BPMN README](README.md)
- [Functionality 1 Models](functionality-1/)
- [Functionality 2 Models](functionality-2/)
- [Design Evaluation and Future Development](design-evaluation-and-future-development.md)
- [Case Study Analysis](../../docs/case-study-analysis.md)
- [Selected Functionalities](../../docs/selected-functionalities.md)
- [Traceability](../../docs/traceability.md)
