
# Operational BPMN Validation — Scenario-Based Walkthroughs.

| Field | Details |
|---|---|
| Module | Distributed and Enterprise Software Development (UFCFTR-30-3) |
| Project | Bristol Regional Food Network — Online Food Marketplace |
| Use Case | UC1 — Producer Product Listing and Inventory Management |
| Contributor | Zaineldin Sharaf (Member 3) |
| Sprint | 3 |
| Testing Level | Non-executable operational BPMN models |

## 1. Purpose

This document defines test scenarios for evaluating the expected behaviour of the non-executable operational BPMN models developed for Functionality 1 and Functionality 2.

The scenarios cover successful process paths, alternative decisions, invalid inputs, external service failures, administrative intervention and automated inventory updates.

The purpose is to establish whether the operational workflows adequately represent the business requirements and provide a reference for evaluating the corresponding executable Camunda processes.

### Testing Scope

These scenarios specifically relate to the original non-executable operational BPMN models located within `models/operational-bpmn/`.

Unlike the executable Camunda models, these diagrams focus on representing business process logic, participant responsibilities, decision paths and exception handling independently of implementation-specific configurations.

The scenarios are intended for manual walkthroughs of the diagrams, following sequence flows and evaluating gateway outcomes under different conditions. They are not automated software tests and do not represent recorded execution results.

Testing of the executable Camunda processes, including process variables, forms, service workers and external integrations, is a separate group activity.

## 2. Testing Approach

The scenarios are derived from the operational BPMN models, the agreed functionality scope and the business rules identified during the case-study analysis.

Each scenario specifies:

- The scenario being evaluated.
- The initial condition or triggering event.
- The expected operational process behaviour.
- The expected outcome.

Particular attention is given to exclusive gateway outcomes, event-based decisions, correction loops, boundary timer events and external service interactions.

Successful process completion does not necessarily mean that a product is published or made available. Rejecting an invalid submission or withholding an unverified listing may also represent correct process behaviour.

During a manual walkthrough, the relevant start event is identified and the sequence flows are followed according to the scenario conditions. The resulting process path can then be compared against the expected outcome to identify missing activities, incorrect decisions or incomplete exception handling.

## 3. Functionality 1 — Product Listing, Validation and Publication

### 3.1 Normal Process Scenarios

| Scenario | Input or Condition | Expected Process Behaviour | Expected Outcome |
|---|---|---|---|
| Valid standard product | Complete product details without an organic claim | Validate details, bypass certification verification, save product and record traceability | Product published successfully |
| Valid organic product | Complete product details with a valid organic certification claim | Request external verification and receive a successful certification result | Product published with verified organic status |
| Product traceability | Validated product ready for publication | Execute the Record product traceability call activity | Product origin and traceability information recorded |
| Publication notification | Product successfully published | Notify the producer following publication | Producer informed of successful listing |

### 3.2 Validation and Certification Scenarios

| Scenario | Input or Condition | Expected Process Behaviour | Expected Outcome |
|---|---|---|---|
| Missing mandatory information | Product name or required information missing | Validation fails and corrections are requested | Product is not published |
| Invalid product price | Negative product price | Pricing validation fails and correction workflow begins | Invalid listing prevented |
| Invalid stock quantity | Negative initial stock quantity | Stock validation fails | Producer must correct the submission |
| Invalid seasonal dates | Season end precedes season start | Seasonal date validation fails | Invalid availability period rejected |
| Successful correction | Producer supplies corrected product information | Corrected details are received and validation repeats | Listing continues if validation succeeds |
| Rejected organic claim removed | Certification rejected and producer agrees to remove the claim | Remove organic claim and continue publication | Product published without organic status |
| Rejected organic claim retained | Certification rejected and producer refuses to remove the claim | Follow the listing-withholding path | Product is not published |

### 3.3 External Service and Administrative Scenarios

| Scenario | Input or Condition | Expected Process Behaviour | Expected Outcome |
|---|---|---|---|
| Certification service timeout | No certification response within the configured response period | Timeout event triggers the retry decision | Verification retried if attempts remain |
| Repeated certification failure | Certification service remains unavailable after permitted attempts | Escalate to the Marketplace Administrator | Manual certification review initiated |
| Manual certification approval | Administrator verifies the submitted evidence | Record verified certification status and continue publication | Product published with verified organic status |
| Manual certification rejection | Administrator cannot verify certification evidence | Follow the rejection path | Listing withheld |
| Overdue administrative review | Manual review remains incomplete after 24 hours | Non-interrupting boundary timer triggers escalation | Review flagged as overdue without cancelling the original review |

### 3.4 Expected Business Rule Coverage

The Functionality 1 scenarios evaluate the following business rules:

- **BR-01:** Product information must be validated before publication.
- **BR-02:** Organic certification claims must be verified.
- **BR-03:** Certification failures and exceptional circumstances must be handled appropriately.
- **BR-10:** Product traceability information must be maintained.

A critical expected outcome is that no product should be published as organic without successful certification verification or approved manual evidence.

## 4. Functionality 2 — Inventory and Seasonal Availability Management

### 4.1 Stock and Availability Scenarios

| Scenario | Input or Condition | Expected Process Behaviour | Expected Outcome |
|---|---|---|---|
| Valid stock update | Positive stock quantity within the current season | Validate and save the update, then evaluate availability | Product available |
| Zero stock | Stock quantity updated to zero | Make product unavailable and request an out-of-stock notification | Product unavailable |
| Restocking within season | Previously unavailable product receives positive stock during its season | Evaluate stock and seasonal availability | Product becomes available |
| Restocking outside season | Positive stock quantity outside the permitted season | Follow the unavailable-outside-season path | Product remains unavailable |
| Low stock | Positive stock quantity below the configured low-stock threshold | Request a low-stock notification through the Notification Service | Low-stock alert requested |
| Sufficient stock | Stock quantity at or above the low-stock threshold | Bypass the low-stock notification task | No low-stock alert requested |
| Zero-stock notification distinction | Stock quantity equals zero | Follow the out-of-stock path without treating zero as positive low stock | Out-of-stock notification requested |

### 4.2 Validation and Administrative Scenarios

| Scenario | Input or Condition | Expected Process Behaviour | Expected Outcome |
|---|---|---|---|
| Invalid stock quantity | Negative stock quantity submitted | Validation fails and corrections are requested | Invalid quantity is not saved |
| Invalid seasonal dates | Season end precedes season start | Seasonal date validation fails | Invalid dates are not saved |
| Corrected stock update | Producer submits valid replacement information | Return to the validation subprocess | Corrected update processed |
| Correction limit exceeded | Repeated invalid stock submissions reach the permitted limit | Escalate to the Marketplace Administrator | Administrative review initiated |
| Additional correction authorised | Administrator permits another correction | Return to the correction request workflow | Producer receives another opportunity to correct the update |
| Administrative rejection | Administrator rejects the invalid update | Follow the Stock update rejected end event | Existing valid inventory information remains unaffected |
| Administrative review timeout | Review remains incomplete after 48 hours | Interrupting boundary timer terminates the review | Stock update review ends as timed out |

### 4.3 Automatic Seasonal Availability Scenarios

| Scenario | Input or Condition | Expected Process Behaviour | Expected Outcome |
|---|---|---|---|
| Season starts with stock | Seasonal start reached and stock quantity is positive | Call Check product stock status and evaluate the returned quantity | Product made available |
| Season starts without stock | Seasonal start reached and stock quantity is zero | Call reusable stock-checking process and follow the unavailable path | Product remains unavailable |
| Season ends with stock | Seasonal availability period ends while stock remains | Execute Make product unavailable at season end | Product unavailable despite remaining stock |
| Season ends without stock | Seasonal availability period ends while stock is zero | Execute season-end availability workflow | Product remains unavailable |

These scenarios evaluate the intended seasonal business behaviour independently of whether the executable implementation uses native timer events or a separate scheduling mechanism.

Within the non-executable operational model, the timer start events represent the business conditions that initiate each seasonal workflow. The technical scheduling and delivery of these events are outside the scope of this evaluation.

### 4.4 Ordering Integration Scenarios

| Scenario | Input or Condition | Expected Process Behaviour | Expected Outcome |
|---|---|---|---|
| Successful order with remaining stock | Valid stock-reduction request where stock remains positive and the product is in season | Reduce stock, evaluate availability and save updated information | Stock reduced and product remains available |
| Successful order exhausts stock | Purchased quantity equals the available stock quantity | Reduce stock to zero, make product unavailable and request an out-of-stock notification | Product unavailable |
| Successful order creates low stock | Remaining quantity falls below the low-stock threshold but remains positive | Reduce stock and request a low-stock notification | Updated stock saved and alert requested |
| Stock reduction outside season | Valid stock-reduction request received when the product is outside its season | Reduce stock and retain unavailable status | Updated stock saved without restoring availability |

These scenarios begin at the inventory integration point represented by the Order paid – reduce stock message start event.

Customer checkout, payment authorisation and order processing are outside the scope of the operational inventory model.

### 4.5 Expected Business Rule Coverage

The Functionality 2 scenarios evaluate the following business rules:

- **BR-04:** Products with zero stock must be unavailable for purchase.
- **BR-05:** Restocked products may become available when they are within their permitted season.

Additional scenarios evaluate the agreed correction workflow, automated seasonal changes, notification requests and ordering integration.

## 5. Boundary Event Evaluation

The two operational models deliberately use different boundary timer behaviours.

| Functionality | Boundary Event | Type | Expected Behaviour |
|---|---|---|---|
| F1 | Manual review deadline exceeded | Non-interrupting | Initiates escalation while allowing certification review to continue |
| F2 | Review deadline exceeded | Interrupting | Cancels the unresolved administrative review and follows the timeout path |

The distinction reflects different operational requirements. Certification evidence may still require investigation after its review deadline, whereas an unresolved invalid stock update can be terminated without applying the proposed changes.

These scenarios should verify not only that the timer path is represented correctly, but also whether the original activity continues or is cancelled as intended.

## 6. Additional Boundary Value Considerations

Several inventory and seasonal conditions require particular attention when evaluating the operational decision logic.

| Condition | Expected Behaviour |
|---|---|
| Stock quantity below zero | Reject the update |
| Stock quantity equal to zero | Product unavailable |
| Stock quantity greater than zero but below the low-stock threshold | Low-stock notification requested |
| Stock quantity equal to the low-stock threshold | No low-stock notification under a strictly below-threshold rule |
| Current date before season start | Product unavailable |
| Current date on season start | Product may become available if stock exists |
| Current date on the final permitted seasonal date | Product remains eligible for availability if stock exists |
| Current date after season end | Product unavailable |

The seasonal boundary expectations follow the inclusive-date interpretation documented for the executable integration.

Although the non-executable BPMN models represent these decisions through gateways and timer events, the precise evaluation of numerical values and dates depends on the corresponding executable implementation.

## 7. Evaluation Criteria

The operational models should be evaluated against the following criteria:

- Invalid product or inventory information cannot proceed through a successful validation path.
- Organic claims cannot be published without verification.
- Certification service unavailability has an alternative resolution path.
- Administrative reviews have explicitly defined deadline behaviour.
- Zero-stock products are unavailable for purchase.
- Positive stock alone does not override seasonal restrictions.
- Seasonal availability can change without further producer intervention.
- Low-stock and out-of-stock notification requests follow their respective conditions.
- Successful order integration updates inventory without modelling the complete ordering process.
- Reusable processes return control to their calling workflows after completing their responsibilities.

The evaluation should also consider whether participant responsibilities are clearly defined, alternative paths lead to appropriate outcomes and process activities remain consistent with the agreed functionality scope.

## 8. Testing Limitations

The non-executable operational BPMN models represent the intended business process behaviour rather than a functioning software system.

Manual walkthroughs can help identify logical inconsistencies, missing decision paths, incomplete exception handling and potential modelling errors. However, they cannot independently demonstrate that the corresponding software executes successfully.

The executable implementation must additionally address technical concerns such as:

- Message correlation and process instance identification.
- Duplicate order events and repeated stock-reduction requests.
- Concurrent producer updates and customer purchases.
- Persistence failures and transaction consistency.
- Notification delivery failures.
- Scheduler reliability and stale seasonal events.
- Authentication and authorisation.

These concerns should be evaluated through executable integration testing and Task 2 development rather than treated as verified properties of the operational diagrams.

The scenarios in this document can therefore serve as a reference when comparing the operational design with the executable implementation, while maintaining a clear distinction between intended behaviour and observed results.

## 9. Summary

This document defines 38 operational test scenarios across the two functionalities:

| Functionality | Number of Scenarios |
|---|---:|
| F1 — Product Listing, Validation and Publication | 16 |
| F2 — Inventory and Seasonal Availability Management | 22 |
| **Total** | **38** |

The scenarios provide structured coverage of normal workflows, alternative paths, validation failures, external service exceptions, administrative intervention, seasonal automation and inventory integration.

Their purpose is to support the evaluation of the non-executable operational BPMN models, requirements traceability and subsequent executable testing without modifying the agreed process designs.

## 10. Related Documentation

- [Operational BPMN README](README.md)
- [Functionality 1 Models](functionality-1/)
- [Functionality 2 Models](functionality-2/)
- [Case Study Analysis](../../docs/case-study-analysis.md)
- [Selected Functionalities](../../docs/selected-functionalities.md)
- [Traceability](../../docs/traceability.md)
