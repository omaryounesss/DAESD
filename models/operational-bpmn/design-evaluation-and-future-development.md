
# Operational BPMN Design Evaluation and Future Development

| Field | Details |
|---|---|
| Module | Distributed and Enterprise Software Development (UFCFTR-30-3) |
| Project | Bristol Regional Food Network — Online Food Marketplace |
| Use Case | UC1 — Producer Product Listing and Inventory Management |
| Contributor | Zaineldin Sharaf (Member 3) |
| Sprint | 3 |

## 1. Introduction

The operational BPMN models developed for Functionality 1 and Functionality 2 establish the business process foundation for product listing, certification verification, product traceability, inventory management and seasonal availability within the marketplace.

The models translate the agreed functional scope into structured operational workflows, incorporating participant responsibilities, automated activities, decision points, external service interactions and exception handling.

This document evaluates the design approach adopted during operational modelling, explains the separation between business process design and technical implementation, and identifies opportunities for further marketplace development during Task 2.

The evaluation focuses on the original non-executable operational BPMN models while acknowledging relevant developments introduced through the executable Camunda implementation.

## 2. Functionality 1 — Product Listing, Validation and Publication

### 2.1 External Certification Service Integration

The product listing process incorporates interaction with an external Organic Certification Service to support the verification of organic claims submitted by producers.

The model includes alternative paths for unsuccessful verification, service response timeouts, repeated verification attempts and escalation to manual administrative review.

This approach allows the marketplace to respond to external service unavailability without automatically approving unverified organic claims or immediately rejecting otherwise valid product listings.

The combination of automated verification and human intervention provides a balance between operational efficiency and appropriate administrative oversight.

As the marketplace develops, additional service monitoring and administrative queue management could complement the existing certification workflow.

### 2.2 Administrative Review and Escalation

The manual certification review subprocess incorporates a non-interrupting boundary timer to represent escalation when a review exceeds its expected completion period.

The non-interrupting behaviour allows the original review to remain active while the escalation path is initiated.

This design supports continued administrative assessment without requiring the marketplace to make an automatic certification decision solely because a deadline has been exceeded.

Further development could introduce configurable escalation policies or administrative workload management according to the operational needs of the marketplace.

### 2.3 Product Information Validation

The validation subprocess separates product information checks from subsequent certification and publication activities.

This ensures that the intended publication workflow depends on the successful completion of the relevant validation stages.

The operational design distinguishes between the validation of submitted product information and the external verification of organic claims.

As the marketplace expands, additional mechanisms for producer accountability, supporting evidence and periodic product information reviews could complement the established validation process.

### 2.4 Reusable Product Traceability

Product traceability is represented through a separate reusable process invoked during the product listing workflow.

Separating traceability from the main publication process supports modularity and improves the readability of the operational model.

The current design focuses on traceability information associated with product registration and publication, consistent with the selected functionality.

Future marketplace development could extend this foundation to support additional product lifecycle activities, including batch tracking, distribution records and product recall management.

Such extensions would build upon the existing traceability design while introducing responsibilities beyond the initial product listing process.

## 3. Functionality 2 — Inventory and Seasonal Availability Management

### 3.1 Inventory Update Design

The inventory management model represents stock changes initiated through producer updates, seasonal events and integration with successful customer orders.

The model establishes the business decisions required to determine whether a product should remain available, become unavailable or generate a stock-related notification.

Representing these activities through distinct operational paths makes their respective triggers and responsibilities identifiable.

Technical mechanisms such as transaction isolation, database locking and inventory version management belong to the implementation layer and can support these workflows without requiring additional complexity within the operational diagrams.

Further development could evaluate inventory behaviour under increased levels of concurrent marketplace activity.

### 3.2 Seasonal Availability Automation

The seasonal availability workflows represent automatic changes to product availability at the beginning and end of a product's defined season.

The separation of season-start and season-end behaviour makes the intended business outcomes explicit.

The season-start workflow additionally incorporates a reusable stock status check, ensuring that seasonal eligibility alone does not determine product availability.

The executable implementation further develops this operational design through a per-product scheduling mechanism and stale event protection, as documented in the project traceability records.

Future development could evaluate scheduling performance across larger product catalogues and changing seasonal availability requirements.

### 3.3 Producer Notification Design

The inventory management model incorporates low-stock and out-of-stock notifications through an external Notification Service.

This separates the responsibility for determining when a notification is required from the technical responsibility for delivering it.

The distinction allows inventory management to remain focused on product availability and stock-related business decisions.

The executable implementation further supports this design through persistent notification events and simulated idempotent receipts.

Additional notification channels, delivery monitoring and retry mechanisms could be considered during future marketplace development without changing the fundamental operational purpose of the existing notification activities.

### 3.4 Inventory Management Across Sales Channels

The producer stock update workflow provides a mechanism for maintaining inventory information when stock quantities change independently of online marketplace orders.

This supports producers who manage their inventory across different sales channels.

Future development could extend this capability through integration with external inventory management systems, automated stock reconciliation or additional producer-facing inventory management tools.

These extensions could reduce the amount of manual stock maintenance required as producer participation increases.

### 3.5 Ordering Process Integration

The message-triggered stock reduction workflow establishes an integration point between inventory management and the ordering process.

Its operational responsibility begins when a stock-reduction request is received following a successful order.

The workflow represents the subsequent inventory-related activities, including stock deduction, availability assessment and stock-related notifications.

The ordering and payment workflows themselves remain outside the selected operational modelling scope.

The executable implementation develops this integration through order identifiers, stock reservations and duplicate deduction protection, as recorded in the project traceability documentation.

This separation supports integration between use cases while maintaining clearly defined operational responsibilities.

## 4. Architectural Considerations

### 4.1 Separation of Business Logic and Data Management

Both operational functionalities interact with the Product Catalogue to support product registration and inventory management.

The BPMN data stores and associations identify the information dependencies required by the operational workflows.

Database schemas, transaction boundaries and persistence mechanisms are implementation-level considerations that support these information dependencies.

Maintaining this separation allows the operational models to communicate business behaviour without becoming dependent on a particular database technology or storage architecture.

### 4.2 Scalability and Distributed Processing

The operational models establish process behaviour that can be applied across multiple producers, products and marketplace activities.

The separation of responsibilities between marketplace participants, automated services and external systems provides a foundation for distributed implementation.

As the marketplace expands, executable performance evaluation could examine concurrent process instances, external service demand, worker capacity and resource utilisation.

These activities would evaluate the technical implementation under increased operational demand rather than alter the underlying business process design.

### 4.3 Security and Participant Responsibilities

The BPMN participants and lanes identify the operational responsibilities of producers, marketplace administrators and automated platform services.

This establishes a clear distinction between producer activities, administrative decisions and automated processing.

Authentication, authorisation and product ownership enforcement can complement these responsibilities at the application and service levels.

Keeping security enforcement within the appropriate technical components allows the operational diagrams to remain focused on business process behaviour and participant interactions.

## 5. Opportunities for Task 2 Development

The operational BPMN models establish a foundation for subsequent marketplace development.

As the project progresses into Task 2, the existing designs provide opportunities for further technical development and system integration.

| Development Opportunity | Related Functionality | Potential Benefit |
|---|---|---|
| Advanced inventory transaction management | F2 | Support concurrent marketplace activities |
| Application-level access control | F1 and F2 | Support secure producer and administrator interactions |
| Distributed data synchronisation | F1 and F2 | Maintain consistency across marketplace components |
| Enhanced notification delivery mechanisms | F2 | Improve communication reliability |
| Seasonal automation performance evaluation | F2 | Support larger product catalogues |
| Configurable administrative review policies | F1 | Support increased certification review demand |
| Integration with external inventory systems | F2 | Support producers operating across multiple sales channels |
| Extended product lifecycle traceability | F1 | Provide greater visibility beyond initial publication |
| External service monitoring | F1 and F2 | Support operational reliability as the marketplace expands |

These opportunities represent potential extensions and technical considerations beyond the current operational modelling scope.

Their adoption should be determined collectively during Task 2, considering the agreed requirements, technical feasibility and available development time.

## 6. Design Trade-offs and Modelling Scope

An important consideration throughout operational modelling was maintaining an appropriate level of detail.

The models incorporate business-relevant activities, decisions, participant interactions, reusable processes and exception handling while maintaining a distinction between operational behaviour and technical implementation.

Representing every database operation, infrastructure recovery mechanism, security check and communication protocol directly within the operational BPMN diagrams would increase their complexity and reduce their accessibility to stakeholders.

The adopted modelling approach therefore provides a balance between operational detail, readability and implementation readiness.

Technical refinements can be introduced within the executable implementation while preserving traceability to the original operational design.

This separation also supports collaboration between group members by maintaining distinct but complementary responsibilities across strategic modelling, operational modelling and executable implementation.

## 7. Conclusion

The operational BPMN models provide structured representations of the selected product listing and inventory management functionalities.

The incorporation of validation subprocesses, reusable call activities, external service interactions, administrative review, boundary events, seasonal automation and alternative process paths establishes a detailed operational foundation for the marketplace.

The design also supports integration with subsequent implementation activities while maintaining the boundaries of the selected use case.

The opportunities identified within this document demonstrate how the existing operational designs could support further technical development, increased marketplace demand and additional system capabilities.

The distinction between operational modelling and executable implementation allows the existing models to remain useful for stakeholder communication, requirements traceability and continued system development.

## 8. Related Documentation

- [Operational BPMN README](README.md)
- [Operational Model Validation](operational-model-validation.md)
- [Case Study Analysis](../../docs/case-study-analysis.md)
- [Selected Functionalities](../../docs/selected-functionalities.md)
- [Traceability](../../docs/traceability.md)
