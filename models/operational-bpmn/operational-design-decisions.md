
# Operational BPMN Design Decisions and Justification

| Field | Details |
|---|---|
| Module | Distributed and Enterprise Software Development (UFCFTR-30-3) |
| Project | Bristol Regional Food Network — Online Food Marketplace |
| Use Case | UC1 — Producer Product Listing and Inventory Management |
| Contributor | Zaineldin Sharaf (Member 3) |
| Sprint | 3 |

## 1. Purpose

This document provides a justification of the BPMN modelling techniques adopted during the development of the operational models for Functionality 1 and Functionality 2.

While the operational BPMN README describes the individual workflows, this document evaluates the rationale behind their structure, the suitability of the selected BPMN elements and how these compare with alternative modelling approaches.

The evaluation retrospectively examines the existing operational designs rather than proposing changes to the agreed functional scope.

## 2. Event-Based and Exclusive Gateways

### 2.1 Event-Based Gateway for Certification Verification

**Applicable functionality:** F1

The certification verification workflow uses an event-based gateway to distinguish between receiving a response from the external Organic Certification Service and reaching the response timeout.

An exclusive gateway would be more appropriate when selecting a path based on information already available to the process. In this situation, however, the platform must wait for one of two possible events before determining how to proceed.

The event-based gateway therefore represents the asynchronous nature of external certification verification more accurately.

This approach also makes external service unavailability an explicit part of the operational workflow rather than treating it as an undocumented technical exception.

### 2.2 Exclusive Gateways for Business Decisions

**Applicable functionalities:** F1 and F2

Exclusive gateways are used where the marketplace must select between mutually exclusive business outcomes.

Examples include product validation, organic certification approval, stock availability and seasonal eligibility.

Parallel gateways would be unsuitable for these decisions because they would represent multiple paths being activated rather than selecting the appropriate outcome.

Using exclusive gateways makes the business rules visible and supports traceability between the operational models and the agreed functional requirements.

## 3. Boundary Timer Behaviour

### 3.1 Non-Interrupting Certification Review Timer

**Applicable functionality:** F1

The manual certification review subprocess incorporates a non-interrupting boundary timer.

An interrupting timer would terminate the ongoing review when its deadline was exceeded. This could prevent an administrator from completing an otherwise legitimate certification assessment.

The non-interrupting approach instead allows an overdue review to be flagged while the original assessment remains active.

This supports administrative accountability without automatically determining the outcome of an unresolved certification claim.

### 3.2 Interrupting Stock Review Timer

**Applicable functionality:** F2

The administrative review of invalid stock updates incorporates an interrupting boundary timer.

The timer establishes a defined completion period for administrative intervention. If the deadline is exceeded, the pending review is terminated without applying the invalid stock update.

In contrast to the non-interrupting certification review timer in Functionality 1, this approach represents a definitive timeout outcome rather than an additional escalation activity.

The different timer behaviours reflect the distinct operational purposes and intended outcomes of the two administrative review activities.

## 4. Process Decomposition and Reusability

### 4.1 Expanded Validation Subprocesses

**Applicable functionalities:** F1 and F2

Both operational models use expanded subprocesses to represent validation activities.

An alternative approach would be to represent every validation activity directly within the main process.

Although this would expose the same individual checks, it would increase the complexity of the surrounding workflow and make the main business decisions more difficult to identify.

Expanded subprocesses provide a structured representation of validation while maintaining visibility of the individual checks.

This supports both detailed technical interpretation and higher-level stakeholder understanding.

### 4.2 Reusable Call Activities

**Applicable functionalities:** F1 and F2

The product traceability and stock status checking activities are represented through separate BPMN processes referenced by call activities.

An embedded subprocess would keep the corresponding behaviour within its parent process definition.

A call activity instead allows the behaviour to be defined independently and referenced by another process.

This approach supports modularity and provides opportunities for reuse during subsequent marketplace development.

For example, product traceability could support additional product lifecycle activities, while stock retrieval could be referenced by other inventory-related workflows.

These potential uses do not require the current operational scope to be extended.

## 5. Event-Driven Inventory Management

### 5.1 Independent Seasonal Workflows

**Applicable functionality:** F2

Season-start and season-end activities are represented as independently triggered workflows rather than being incorporated into the producer stock update sequence.

Seasonal availability changes may occur without a producer submitting new information.

Restricting seasonal checks to producer-initiated updates would therefore make automatic availability changes dependent on user interaction.

Independent timer-triggered workflows establish that seasonal changes can initiate operational behaviour separately from manual stock updates.

The distinction between season-start and season-end activities also makes their different business outcomes explicit.

### 5.2 Message-Triggered Stock Reduction

**Applicable functionality:** F2

Stock reduction following a successful order is represented through a message-triggered workflow.

An alternative would be to incorporate the complete ordering and payment process into the inventory management model.

However, doing so would extend the model beyond the selected functionality and duplicate responsibilities belonging to another use case.

The message-triggered approach establishes an integration boundary through which the inventory process can respond to a successful order without representing the complete customer ordering journey.

This supports separation of responsibilities between interconnected marketplace processes.

## 6. Participant and Communication Design

### 6.1 Black-Box External Participants

**Applicable functionalities:** F1 and F2

External participants are represented using black-box pools where their internal activities are not part of the selected operational scope.

Modelling the internal processes of external services would require assumptions about their implementation and responsibilities.

Black-box pools instead identify the participants involved and the communication exchanged with the marketplace.

This allows the operational models to establish external integration boundaries without prescribing how independently managed services must operate internally.

### 6.2 Message Flows and Sequence Flows

**Applicable functionalities:** F1 and F2

Sequence flows represent the progression of activities within a process, while message flows represent communication between separate participants.

Maintaining this distinction is particularly important within a distributed marketplace because external participants do not necessarily operate within the same process execution environment.

The selected modelling approach distinguishes internal orchestration from external communication and supports subsequent identification of service integration requirements.

### 6.3 Notification Responsibilities

**Applicable functionalities:** F1 and F2

Functionality 1 represents direct communication with the producer during the product listing workflow, while Functionality 2 uses a separate Notification Service for stock-related alerts.

The distinction reflects the different purposes of these communications.

Product listing messages support the producer-facing listing workflow, including correction requests, certification decisions and communication of final listing outcomes.

Stock-related notifications communicate inventory conditions without requiring a producer response within the same process instance.

Representing these responsibilities separately allows the models to distinguish producer-facing listing communication from dedicated inventory alert delivery.

This distinction is also documented in the group's executable integration traceability records.

## 7. Data Representation

**Applicable functionalities:** F1 and F2

Data stores and data associations are used to represent the information dependencies of the operational workflows.

The Product Catalogue, Certification Records and Traceability Records identify the information resources involved in product listing and inventory management.

An alternative approach would be to include detailed database operations and storage structures within the process diagrams.

However, this would introduce implementation-specific detail into models intended to communicate operational behaviour.

The selected approach identifies the required information interactions while allowing the executable implementation to determine appropriate persistence mechanisms.

## 8. Design Decision Summary

| Design Decision | Alternative Approach | Main Design Benefit |
|---|---|---|
| Event-based certification gateway | Data-based decision gateway | Represents asynchronous external responses |
| Exclusive business decision gateways | Parallel routing (unsuitable for mutually exclusive outcomes) | Represents mutually exclusive outcomes |
| Non-interrupting certification timer | Interrupting review timeout | Preserves ongoing certification assessment |
| Interrupting stock review timer | Non-interrupting escalation | Establishes a defined review termination point |
| Expanded validation subprocesses | Individual tasks in the main workflow | Improves process organisation |
| Reusable call activities | Embedded subprocesses | Supports modularity and reuse |
| Independent seasonal workflows | Producer-dependent seasonal checks | Represents automatic availability changes |
| Message-triggered stock reduction | Combined ordering and inventory workflow | Maintains use case boundaries |
| Black-box external participants | Detailed external process models | Avoids unsupported implementation assumptions |
| Separate stock notification service | Direct producer communication | Separates notification delivery responsibilities |
| BPMN data stores and associations | Detailed database modelling | Maintains implementation independence |

## 9. Conclusion

The operational BPMN design incorporates modelling techniques appropriate to the business behaviour represented by each functionality.

The use of event-driven communication, conditional routing, differentiated timer behaviour, reusable processes and external participant boundaries supports the representation of a marketplace operating across multiple participants and services.

The design decisions establish a balance between operational detail, readability, modularity and implementation independence.

They also provide a foundation for subsequent executable development while maintaining traceability to the strategic models and agreed functional scope.

The comparison with alternative modelling approaches demonstrates how different BPMN elements can represent distinct operational requirements without introducing unnecessary complexity or expanding the responsibilities of the selected use case.

## 10. Related Documentation

- [Operational BPMN README](README.md)
- [Operational Model Validation](operational-model-validation.md)
- [Design Evaluation and Future Development](design-evaluation-and-future-development.md)
- [Functionality 1 Models](functionality-1/)
- [Functionality 2 Models](functionality-2/)
- [Selected Functionalities](../../docs/selected-functionalities.md)
- [Traceability](../../docs/traceability.md)

## 11. Technical Reference

Camunda (n.d.) *Workflow patterns*. Available at: https://docs.camunda.io/docs/components/concepts/workflow-patterns/ (Accessed: 7 December 2026).
