
# Operational BPMN Models

| Field | Details |
|---|---|
| Module | Distributed and Enterprise Software Development (UFCFTR-30-3) |
| Project | Bristol Regional Food Network — Online Food Marketplace |
| Use Case | UC1 — Producer Product Listing and Inventory Management |
| Contributor | Zaineldin Sharaf (Member 3) |
| Functionalities | F1 — Product Listing, Validation and Publication; F2 — Inventory and Seasonal Availability Management |

## Overview

This directory contains the operational BPMN models developed for Use Case 1: Producer Product Listing and Inventory Management.

The models expand the high-level activities identified in the group's strategic BPMN into detailed operational workflows, including user interactions, automated tasks, decision gateways, external service communication, exception handling and data management.

Two major functionalities are covered:

1. **Functionality 1:** Product Listing, Validation and Publication
2. **Functionality 2:** Inventory and Seasonal Availability Management

Both functionalities have been designed to reflect the stakeholder requirements identified during Sprint 1, while providing sufficient operational detail to support executable process implementation in Camunda.

The models separate business process design from implementation-specific configuration, allowing the underlying workflows to remain understandable independently of the technologies used to execute them.

## Functionality 1 — Product Listing, Validation and Publication

### Purpose

This process allows registered producers to submit product listings to the marketplace. The platform validates the submitted information, verifies organic certification claims where applicable, and publishes approved listings to the product catalogue.

The process also handles invalid submissions, rejected certification claims, unavailable certification services and manual administrative reviews.

### BPMN Participants

| Participant | Responsibility |
|---|---|
| Producer | Submits product information, corrects invalid details and responds to rejected organic claims |
| Marketplace Platform | Validates product information, communicates with external services, manages publication and records traceability |
| Marketplace Administrator | Manually reviews certification evidence when automated verification cannot be completed |
| Organic Certification Service | Provides external verification of organic certification claims |

### Main Workflow

1. The producer submits product details to the marketplace.
2. The platform validates mandatory fields, pricing, stock quantities, seasonal dates, origin information, allergens and certification details.
3. Invalid submissions are returned to the producer for correction.
4. Valid submissions are checked for organic certification claims.
5. Where an organic claim exists, the platform requests verification from the external certification service.
6. Successfully verified products proceed to publication.
7. The platform prepares and saves the listing, records product traceability and publishes the product.
8. The producer receives a publication notification.

### Alternative and Exception Handling

| Scenario | Process Response |
|---|---|
| Invalid product details | Request corrections and repeat validation |
| No organic certification claim | Continue directly towards publication |
| Organic certification rejected | Notify producer and request a decision to remove the claim |
| Producer removes rejected claim | Remove the claim and continue publication |
| Producer retains rejected claim | Withhold the listing and notify the producer |
| Certification service timeout | Retry verification within the defined attempt limit |
| Repeated verification failure | Escalate to manual administrative review |
| Manual review approved | Record verified status and continue publication |
| Manual review rejected | Withhold the listing |
| Manual review exceeds 24 hours | Trigger a non-interrupting timer escalation and record the overdue review |

### BPMN Modelling Elements

The model includes:

- Message start and intermediate catch events
- User tasks, service tasks and send tasks
- Expanded subprocesses for product validation and manual certification review
- Exclusive and event-based gateways
- Message flows between the marketplace and external participants
- Timer events for certification timeouts and overdue manual reviews
- Alternative and exception paths
- Data objects and data stores for catalogue, certification and traceability information

### Design Rationale

Product validation is grouped into an expanded subprocess to separate individual validation activities from the main publication workflow and improve model readability.

An event-based gateway distinguishes between receiving a certification response and reaching the response timeout. Limited retries and manual administrative review prevent temporary service unavailability from automatically resulting in rejected listings.

The non-interrupting boundary timer allows overdue manual reviews to be escalated without cancelling the review itself.

These decisions balance the producer's need for an efficient listing process against the marketplace's responsibility to maintain accurate product information and trustworthy organic claims.

### Product Traceability

A separate BPMN model, `record_product_traceability.bpmn`, documents the traceability-recording activity associated with product publication.

This supports the marketplace's requirement to maintain product origin and traceability information.

Separating traceability recording into a reusable process reduces the complexity of the main listing workflow and provides an identifiable integration point for future traceability functionality.

### Files

| File | Description |
|---|---|
| `functionality-1/product-listing.bpmn` | Editable operational BPMN model |
| `functionality-1/product-listing.png` | Image export |
| `functionality-1/product-listing.pdf` | PDF export |
| `functionality-1/record_product_traceability.bpmn` | Traceability BPMN model |
| `functionality-1/record_product_traceability.png` | Traceability image export |
| `functionality-1/record_product_traceability.pdf` | Traceability PDF export |

### Implementation Status

Functionality 1 is complete as an operational BPMN model. The corresponding executable Camunda implementation has been developed separately by Member 4, including implementation-specific task configuration, process variables and forms.

The operational model provides the detailed business process design upon which the executable implementation is based.

## Functionality 2 — Inventory and Seasonal Availability Management

### Purpose

This process allows registered producers to update product stock quantities and seasonal availability dates. The marketplace validates these updates and automatically determines whether products should remain available for purchase.

The process also handles invalid stock updates, low-stock and out-of-stock notifications, automatic seasonal availability changes, and stock reductions received from the ordering process.

### BPMN Participants

| Participant | Responsibility |
|---|---|
| Producer | Submits stock and seasonal availability updates and corrects invalid information |
| Marketplace Platform | Validates updates, manages stock quantities, determines availability and updates the product catalogue |
| Marketplace Administrator | Reviews invalid updates that exceed the permitted correction attempts |
| Notification Service | Receives low-stock and out-of-stock notification requests |
| Payment Provider | Represents the external message triggering stock reduction following a successful order |

### Main Workflow

1. The producer submits an updated stock quantity or seasonal availability period.
2. The platform validates the stock quantity and seasonal dates using an expanded validation subprocess.
3. Invalid updates are returned to the producer for correction.
4. Valid updates are saved to the Product Catalogue.
5. The platform checks whether the stock quantity is zero.
6. Products with zero stock are made unavailable and an out-of-stock notification is requested.
7. Products with remaining stock are checked against their seasonal availability dates.
8. Products within their season are made available, while products outside their season remain unavailable.
9. The platform checks whether the remaining stock is below the low-stock threshold and requests a notification where necessary.
10. The process ends once the stock status has been updated.

### Alternative and Exception Handling

| Scenario | Process Response |
|---|---|
| Invalid stock quantity or seasonal dates | Request corrections and repeat validation |
| Correction attempt limit exceeded | Escalate to Marketplace Administrator |
| Administrator allows another correction | Return the update for correction |
| Administrator rejects the update | End the process without applying the invalid update |
| Administrative review exceeds 48 hours | Trigger an interrupting timer and end the review as timed out |
| Stock quantity reaches zero | Make the product unavailable and request an out-of-stock notification |
| Product is outside its season | Keep the product unavailable |
| Product is restocked within its season | Make the product available |
| Product is restocked outside its season | Keep the product unavailable |
| Stock falls below the low-stock threshold | Request a low-stock notification |

### Automatic Seasonal Availability

The model includes two timer-triggered workflows:

- **Season start:** The platform checks the product's current stock quantity using the reusable `check_product_stock_status` process. Products with available stock can be made available when their season begins.
- **Season end:** The platform automatically makes products unavailable when their seasonal availability period ends.

These workflows maintain product availability without requiring a producer to submit another update when a season begins or ends.

The two timer events represent distinct business events with different operational outcomes. The season-start workflow requires a stock check before availability can be restored, whereas the season-end workflow makes the product unavailable regardless of its remaining stock quantity.

The scheduling mechanism used in the executable implementation must preserve these business rules without introducing duplicate availability updates.

### Stock Reduction Integration

A separate message-triggered workflow handles stock reductions following successful orders.

The platform reduces the stock quantity by the purchased amount, checks whether the product should remain available, requests low-stock or out-of-stock notifications where appropriate, and saves the final stock and availability status to the Product Catalogue.

This represents the inventory-management response to an order, rather than the ordering or payment process itself, which is outside the scope of this model.

### BPMN Modelling Elements

The model includes:

- Message start and intermediate catch events
- Timer start events for seasonal changes
- User tasks, service tasks and send tasks
- An expanded subprocess for stock and seasonal date validation
- A reusable call activity for checking product stock status
- Exclusive gateways for validation, stock levels and seasonal availability
- Message flows between the marketplace and external participants
- An interrupting boundary timer for overdue administrative reviews
- Correction loops, alternative paths and exception handling
- Data associations with the Product Catalogue

### Design Rationale

The validation subprocess separates stock quantity and seasonal date checks from the main inventory workflow. Correction attempts are limited to prevent indefinite correction loops, with administrative review providing an alternative resolution mechanism.

Stock quantity and seasonal availability are evaluated separately because a product with remaining stock is not necessarily available for purchase.

The interrupting boundary timer terminates an unresolved administrative review after the defined deadline, preventing an invalid update from remaining indefinitely within the review process.

Separate message-triggered and timer-triggered workflows allow inventory management to respond to producer actions, seasonal changes and successful orders independently.

### Reusable Stock Status Process

A separate BPMN model, `check-product-stock-status.bpmn`, represents the reusable stock-checking activity.

The process retrieves the current stock quantity from the Product Catalogue and returns it for use by the calling workflow.

This process is referenced by the season-start automation through a call activity.

Separating stock retrieval into a reusable process provides an opportunity for future workflows to access the same stock-checking functionality without duplicating its process definition.

### Files

| File | Description |
|---|---|
| `functionality-2/inventory-seasonal-availability.bpmn` | Editable operational BPMN model |
| `functionality-2/inventory-seasonal-availability.png` | Image export |
| `functionality-2/inventory-seasonal-availability.pdf` | PDF export |
| `functionality-2/check-product-stock-status.bpmn` | Reusable stock-check BPMN model |
| `functionality-2/check-product-stock-status.png` | Stock-check image export |
| `functionality-2/check-product-stock-status.pdf` | Stock-check PDF export |

### Implementation Status

Functionality 2 is complete as an operational BPMN model, including the reusable stock-checking process and inventory integration point.

The corresponding executable Camunda implementation has been developed separately by Member 4, with implementation-specific service task configuration, process variables, scheduling and external service integration.

## Notification Design

The two functionalities represent different communication requirements.

Functionality 1 models direct communication with the producer because correction requests, certification decisions and publication outcomes form part of the producer's interaction with the listing process.

Functionality 2 represents automated stock alerts through a separate Notification Service, allowing inventory monitoring to initiate notifications independently of an active producer interaction.

This distinction concerns the operational representation of communication rather than requiring separate notification technologies. Both functionalities could use a shared notification infrastructure in the Task 2 product.

## Business Rule Coverage

The operational models address the following business rules identified in the case-study analysis:

| Business Rule | Operational Representation |
|---|---|
| BR-01 — Product listing validation | F1 product validation subprocess and correction workflow |
| BR-02 — Organic certification verification | F1 external certification verification and certification decision gateway |
| BR-03 — Exception handling | F1 certification retries, manual review and correction paths |
| BR-04 — Zero-stock availability | F2 stock quantity checks and automatic removal from availability |
| BR-05 — Restocking and seasonal availability | F2 seasonal checks and availability restoration |
| BR-10 — Product traceability | F1 reusable product traceability process |

Additional operational behaviours, including seasonal automation, stock alerts and administrative review, support the agreed functionality scope.

## Model Consistency and Traceability

The operational BPMN models form the connection between stakeholder-level requirements, strategic business processes and executable implementation.

The relationship between the modelling levels is:

1. **i* models:** Identify stakeholder goals, dependencies and requirements.
2. **Strategic BPMN:** Represents the high-level business processes required to satisfy those requirements.
3. **Operational BPMN:** Expands the strategic processes into detailed workflows, decisions, interactions and exception paths.
4. **Executable Camunda models:** Implement the operational behaviour using configured tasks, forms, variables and workers.

Functionality 1 expands the strategic subprocess **Manage product listings**, while Functionality 2 expands **Manage inventory and availability**.

Detailed mappings between these modelling levels are maintained in [traceability.md](../../docs/traceability.md).

## Task 2 Integration Readiness

The operational models establish several integration points for the wider marketplace product.

| Integration Point | Intended Role in Task 2 |
|---|---|
| Product Catalogue | Provides validated product information, stock quantities and availability status for customer-facing marketplace functionality |
| Organic Certification Service | Supports verification of organic certification claims through an external service |
| Traceability Records | Provides product origin and traceability information for future traceability functionality |
| Notification Service | Supports automated low-stock and out-of-stock alerts |
| Order paid – reduce stock | Provides the inventory-side integration point for successful orders from Use Case 2 |
| Reusable stock-checking process | Supports retrieval of current stock information by relevant workflows |

The separation of reusable processes, external participants and data stores supports future extension without requiring the complete redesign of either operational workflow.

Ordering, payment processing and producer registration remain outside the scope of these operational models.

## Legal, Ethical, Social and Professional Considerations

The operational design addresses several LESP considerations relevant to the marketplace:

- **Legal:** Validation of allergen, origin and product date information supports food safety and traceability responsibilities.
- **Ethical:** Organic claims must be verified before products are published as organic, reducing the risk of misleading customers.
- **Social:** Accurate stock and seasonal availability information supports customer confidence and reduces unsuccessful purchasing attempts.
- **Professional:** Validation, controlled retries, administrative escalation and explicit exception paths support reliable and maintainable business processes.

The models also consider the balance between automated decision-making and human oversight. Administrative review provides an alternative resolution mechanism where automated processing cannot adequately resolve a submission.

These design measures support the wider LESP evaluation but do not independently establish full regulatory compliance.

## Related Documentation

| Document | Purpose |
|---|---|
| [Case Study Analysis](../../docs/case-study-analysis.md) | Stakeholder requirements, business rules and project context |
| [Selected Functionalities](../../docs/selected-functionalities.md) | Agreed scope of Functionality 1 and Functionality 2 |
| [Traceability](../../docs/traceability.md) | Mapping between stakeholder requirements, strategic BPMN, operational BPMN and executable implementation |
| [Strategic BPMN Models](../strategic-bpmn/) | High-level business process models |
| [i* Models](../i-star/) | Stakeholder goals, dependencies and requirements |

## Overall Status

Both operational BPMN functionalities are complete, including their supporting reusable processes and diagram exports.

The models provide the operational design foundation for the executable Camunda implementation and subsequent integration into the Task 2 marketplace product.
