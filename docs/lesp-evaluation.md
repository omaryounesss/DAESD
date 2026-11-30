# Legal, Ethical, Social and Professional (LESP) Evaluation

| | |
|---|---|
| **Project** | Online Food Marketplace – UFCFTR-30-3, Assessment Task 1 |
| **Use case** | Use Case 1 – Producer Product Listing and Inventory Management |
| **Backlog item** | Sprint 3: *Legal, ethical, social and professional (LESP) evaluation* (M2 Mohamed Alabweh with M1 Omar Younes) |
| **Builds on** | [case-study-analysis.md §8](case-study-analysis.md) and the 24 November `task1-lesp-considerations.md`, which this document replaces |
| **Evaluated artefacts** | i\* SD/SR models · strategic BPMN · F1 and F2 operational BPMN · F1, F2 and ordering executables · shared inventory worker, season scheduler, notification and payment simulations (integration candidate, PR #64) |
| **Related** | [traceability.md](traceability.md) · [model-consistency.md](model-consistency.md) |

---

## 1. Purpose and approach

Section 8 of the case-study analysis identified which laws and duties apply. This document goes further: **it judges whether our models and implementation actually meet those duties, where they fall short, and what that means for the design.**

Every issue is traced along the same chain the project uses for consistency:

**stakeholder need → i\* goal, quality or dependency → BPMN element → implementation decision → evaluation → design impact.**

Three questions are asked for each issue:

1. **Does the design satisfy the duty?** Judged against the source, not against what seems reasonable.
2. **What does it cost?** Most LESP measures hurt another i\* quality, usually *Fast listing* or *Low admin effort*. That trade-off is made explicit.
3. **What remains?** The residual risk, and what Task 2 must change.

This is a design evaluation by computing students, not legal advice. The law is stated as at November 2026. Where official guidance is still under review, that is noted.

## 2. Summary

| ID | Issue | Type | Stakeholder | Verdict | Most important change |
|---|---|---|---|---|---|
| E1 | Accurate food and allergen information | Legal | Customer | ◐ Partly met | Allergen information is checked at listing but not carried to the order and delivery |
| E2 | Honest organic claims | Legal, ethical | Customer, Producer | ◐ Partly met | Certification is verified once and never re-checked |
| E3 | Accurate availability | Legal, ethical | Customer | ◐ Partly met | Weekly producer updates can let the site show stock that no longer exists |
| E4 | Personal data in traceability, processes and notifications | Legal | Customer, Producer | ✘ Not yet met | No retention rule; customer-level traceability goes beyond what food law requires |
| E5 | Automated decisions affecting producers | Legal, ethical | Producer | ◐ Mostly met | A review timeout rejects a stock update with no human decision and no notice |
| E6 | Accessibility and digital inclusion | Legal, social | Producer, Administrator | ✘ Not evaluated yet | Camunda Forms are not an accessible producer interface |
| E7 | Auditability and accountability | Professional, legal | Administrator, regulators | ✔ Met for F2, ◐ for F1 | Keep audit records outside Camunda's retention window |
| E8 | Security and professional conduct | Professional | All | ✔ Met with caveats | Credentials and honest reporting of limits |

## 3. Evaluation

### E1 – Accurate food and allergen information

**The duty.** Food sold by distance selling, whether prepacked or not, must have its mandatory allergen information available to the consumer free of charge before the purchase is concluded and at the moment of delivery (Food Standards Agency, no date b). Whatever the chosen method of presentation, the business must always ensure that the allergen information is current and accurate (Food Standards Agency, no date b). For marketplaces specifically, when selling through a third-party website, consumers should be clearly advised where allergen information can be found, before the order is placed (Food Standards Agency, no date a).

**Where it is in our models.**

- i\*: quality *Accurate product information* (Platform); SD dependency *Product details* (Platform on Producer).
- BR-01: a product cannot be published until mandatory information is valid.
- F1 operational and executable: sub-process *Validate product details* containing *Validate allergen and date information*, followed by gateway *Product details valid?* and the correction loop *Request product corrections*.

**Evaluation.**

- **What works:** publication is blocked until allergen fields are present. That satisfies the "before purchase" half of the duty for the listing itself, and it is enforced by the process rather than left to producer discipline.
- **What it cannot do:** validation checks that information is *present and well formed*, not that it is *true*. The platform cannot know whether a jam contains nuts. Responsibility for accuracy stays with the producer as the food business, so the design must make that explicit (a declaration at submission) rather than imply the platform has verified it.
- **What is missing:** the "at the moment of delivery" half is not modelled anywhere. Allergen information lives in the catalogue, but nothing passes it into the order (Use Case 2) or the producer's dispatch. A producer editing a recipe also creates a gap: the current F2 process updates stock and seasons but has no route for changing ingredients, so an existing listing can go stale.
- **Trade-off:** each additional mandatory field hurts the Producer's *Low admin effort* and the Platform's *Fast listing*. We accept this because the harm from a wrong allergen statement is serious and irreversible, whereas the cost to the producer is a few minutes.

**Design impact for Task 2.**

1. Snapshot the allergen information into the order record at checkout, so it can be printed on the producer's dispatch note.
2. Add a producer declaration to the listing form ("I confirm this information is accurate").
3. Treat an ingredient change as a new listing version that goes back through *Validate product details*.

### E2 – Honest organic claims

**The duty.** Food can only be labelled 'organic', or use terms relating to organic production methods, if the product, its labels and any suppliers are certified by an approved UK organic control body (Defra, no date a). Labels must include the control body code number and a statement of agricultural origin (Defra, no date a). Certification is not permanent: where tests show problems, a business must stop selling affected food as organic, and its control body may take further action like revoking its organic certification (Defra, no date b). Giving consumers false or misleading information is also an unfair commercial practice, which section 225 of the Digital Markets, Competition and Consumers Act 2024 prohibits; the Act's consumer provisions came into force on 6 April 2025 (Cooley, 2025).

**Where it is in our models.**

- i\*: SD dependency *Honest (verified) organic claims* (Customer on Platform); goal *Organic claim verified*; quality *Trustworthy organic labelling*; contributions *Request manual review* helps *Trustworthy organic labelling* and hurts *Fast listing*.
- BR-02 and BR-03.
- F1: *Request certification verification* → message *certification-result* (30 s timeout, up to 3 attempts) → *Manually review certification* (Administrator) → *Remove organic claim?* (producer decides).

**Evaluation.**

- **What works — this is the strongest part of the design:**
  - A claim is never published on the producer's word alone. When the service cannot answer, the process escalates to a person instead of defaulting to "verified". That is the correct direction of failure: delay, not deception.
  - On rejection, the producer chooses between removing the claim and withholding the listing. The platform does not silently edit their product, which respects the producer while protecting the customer.
- **What is missing:**
  - Verification happens **once**, at listing. A certificate that expires or is revoked afterwards leaves an organic claim on the site indefinitely. That is exactly the misleading information the DMCC Act targets, and the platform would be the party displaying it.
  - The listing does not store the **control body code**, which customers would need to check a claim themselves.
- **Trade-off:** the 30-second timeout, three retries and manual review deliberately make *Fast listing* worse for organic products. We judge this acceptable because only the organic claim waits; the producer can choose to publish without it.

**Design impact for Task 2.**

1. Store the control body code and certificate expiry date with the listing, and show the code to customers.
2. Add a timer-driven re-verification (for example, a daily cycle that re-checks certificates near expiry), reusing *Request certification verification*. If a certificate lapses, remove the claim and notify the producer.

### E3 – Accurate availability

**The duty.** Showing a product as available when it cannot be supplied misleads the customer about the main characteristics of the offer, which falls under the same unfair commercial practices regime as E2. The case study adds an operational reason: producers also sell offline, so stock drifts.

**Where it is in our models.**

- i\*: goal *Availability kept accurate*; quality *Accurate availability*; Producer quality *Avoid overselling*; Producer tasks *Update stock weekly* and *Update after each sale*.
- BR-04 to BR-06.
- F2: *Stock at zero?* → *Make unavailable at zero stock*; *Within season?*; *Reduce stock by purchased quantity* on *f2-order-paid*.
- Worker: `available = quantity > 0 and withinSeason`; overselling is rejected; each order is deducted once per `orderId`.

**Evaluation.**

- **What works:**
  - Platform sales cannot oversell: the worker refuses a reduction larger than the stock.
  - Job handling is idempotent, so a retried paid-order message never deducts twice. This protects both producer and customer.
  - Availability is derived from one rule in one place, so the website, notifications and processes cannot disagree.
- **What it cannot fix:** offline sales. If a producer updates weekly, the site can show stock that sold at a farmers' market on Tuesday. The low-stock notification helps, but only for platform sales.
- **Seasons:** availability follows each producer's own season dates. The operational model shows this as two season events, and the executable realises them through a per-product scheduler, so a product is never shown in season on a fixed, platform-wide date.
- **Accepted payment is not guaranteed stock.** The ordering demonstration authorises payment, re-checks and reduces stock in one step, and voids the authorisation if the product has become unavailable. That is the right behaviour, but a separate F2 paid-order message with too little stock still ends in an incident rather than a customer explanation.

**Design impact for Task 2.**

1. Keep BR-06 as the legal safeguard: re-check availability at checkout through `check_product_stock_status`.
2. Keep the authorise → re-check → capture-or-void order, and tell the customer in plain words when an order is voided.
3. Show "stock last updated" on listings, so customers can judge the information themselves.

### E4 – Personal data

**The duty.** Under the UK GDPR, personal data must be adequate, relevant and limited to what is necessary in relation to the purposes for which they are processed ('data minimisation') (ICO, no date a). On storage, the ICO says controllers must not keep personal data for longer than they need it, and need to think about – and be able to justify – how long they keep personal data (ICO, no date b). Data held should be reviewed periodically, with controllers expected to erase or anonymise it when they no longer need it (ICO, no date b).

**Personal data in our design.**

- **Producers:** many are sole traders, so their names, contact details and business records are personal data. These can end up in listings, Camunda process variables and Tasklist forms, and producer identifiers are recorded in the F2 `notifications` table.
- **Customers:** order history linked to products through *Traceability records* (BR-10).
- **Administrators:** decisions recorded against their user in Operate and Tasklist.

**Evaluation — this is our weakest area.**

1. **Customer traceability goes beyond the legal minimum.** Section 8 of the analysis justified customer-level records with Regulation 178/2002, Article 18. That article is narrower than we stated. It requires operators to identify any person from whom they have been supplied with a food (Regulation (EC) No 178/2002, Art. 18), and to have systems and procedures to identify the other businesses to which their products have been supplied (Regulation (EC) No 178/2002, Art. 18). It says nothing about final consumers. Keeping each customer's purchases so they can be contacted in an incident (Use Case 3) is a **design choice**, not a legal requirement, so it needs its own justification:
   - a lawful basis (contract performance or legitimate interests, with a balancing test);
   - transparency in the privacy notice;
   - a retention period tied to product shelf life, not "forever".
2. **No retention rule exists anywhere.** Neither the models nor the worker delete or anonymise anything. Waiting process instances are a hidden case: F1's *Submit corrected product details* task has no deadline, so an abandoned listing waits for ever in Camunda with the producer's details in its variables.
3. **Third-party processing is not recorded.** Process variables are stored in the Camunda SaaS cluster, so Camunda acts as a processor. The hosting region and the data processing terms should be known before real data is used.
4. **No ownership control.** Any Tasklist user can update any product in the shared catalogue. With real producers, one producer could change another's stock, which is an accuracy and a security problem.
5. **What works:**
   - Card data never enters our system; payment is delegated (analysis §8).
   - Catalogue database files are excluded from version control, and no credentials are in the repository.
   - Only synthetic demonstration data has been used, so no real personal data has been processed during development.

**Design impact for Task 2.**

1. Add a timer boundary on *Submit corrected product details*, for example 14 days, ending in *Listing withdrawn – no response*. The process then closes and its data can be cleared.
2. Put only identifiers in process variables (`productId`, `producerId`), not names or contact details. Camunda then holds the minimum.
3. Define retention periods for traceability records (shelf life plus an incident margin), notifications and audit records, and anonymise afterwards.
4. Correct §8 of the case-study analysis so it no longer claims that Article 18 requires customer-level records.
5. Authenticate producers and administrators, and let a producer change only their own products.

### E5 – Automated decisions affecting producers

**The duty.** Since the Data (Use and Access) Act 2025, the UK GDPR's rules on solely automated decisions sit in Article 22A onwards. The ICO is still consulting on updating its guidance to reflect that Act (ICO, no date d), so the position is settling. The core expectation is unchanged, however: where a solely automated decision has a significant effect on an individual, they should get information about it, be able to request human intervention or challenge a decision (ICO, no date c), and the controller should carry out regular checks to make sure that its systems are working as intended (ICO, no date c). For a sole-trader producer, having a listing or stock update rejected affects their income, so it is reasonable to treat it as significant.

**Where it is in our models.** The Administrator lane exists precisely to separate human judgement from automation (analysis §3). Gateways that end a producer's request:

| Decision | Who decides | Assessment |
|---|---|---|
| F1 *Product details valid?* = No | Automated | ✔ Not final: the producer is asked to correct |
| F1 *Certification verified?* = No | Certification service | ✔ The decision comes from the control body; the producer chooses what happens next |
| F1 *Organic evidence verified?* | Administrator | ✔ Human decision |
| F2 *Update valid?* = No (attempts < 3) | Automated | ✔ Not final: correction requested |
| F2 *Correction attempts exceeded?* → *Review invalid stock update* | Administrator | ✔ Human decision before rejection |
| F2 *Review deadline exceeded* (PT48H) → *Stock update review timed out* | **Nobody** | ✘ The update ends after 48 hours with no human decision |
| F1 *Manual review deadline exceeded* (PT24H, non-interrupting) → *Flag manual review as overdue* | Escalation only | ◐ Escalated internally, but the producer is not told |

**Evaluation.**

- **Mostly well designed.** No automated rule ends a producer's request outright; every final rejection is either a human decision or the producer's own choice.
- **The exception is the F2 review timeout.** If no administrator acts within 48 hours, the producer's update is dropped and the producer is not informed. In effect, administrator inaction becomes an automated rejection. That is unfair to the producer, and it leaves the catalogue wrong without anyone knowing.
- **F1 is similar but milder.** The overdue manual review is escalated internally, but the producer is told nothing and cannot plan.

**Design impact for Task 2.** On F2 timeout, notify the producer and reassign the review rather than ending silently. On F1 escalation, send the producer a "review delayed" notice. Both reuse existing send-task patterns.

### E6 – Accessibility and digital inclusion

**The duty.** All UK service providers have a legal obligation to make reasonable adjustments under the Equality Act 2010 (GOV.UK, no date a). The private-sector marketplace is not bound by the public sector regulations, but WCAG 2.2 AA is the recognised benchmark: government guidance states that digital services must meet level AA of the Web Content Accessibility Guidelines (WCAG) 2.2 as a minimum (GOV.UK, no date b).

**Evaluation.**

- **Who is affected:** the producers in the case study are small local businesses, so many may have limited digital confidence. The i\* quality *Low admin effort* and the SD dependency *Easy listing process* already capture this.
- **The gap:** both functionalities use Camunda Tasklist forms as the producer interface. These are a demonstration tool, not a customer-facing product, and we have not tested them against WCAG. Their clear labels, visible validation errors and separate correction tasks help, but are not an accessibility evaluation.
- **Notifications:** each notification currently goes through a single channel. One channel can exclude producers who cannot use it.

**Design impact for Task 2.**

1. Build the producer interface (model-consistency I-02) to WCAG 2.2 AA from the start.
2. Write error messages from *Request product corrections* in plain language and point to the exact field.
3. Offer an alternative notification channel.

Treat accessibility as a requirement in Task 2, not something tested at the end.

### E7 – Auditability and accountability

**The duty.** The organisation must be able to explain decisions such as why a listing was withheld or a product suspended. This supports the UK GDPR accountability principle and food-incident investigation (Use Case 3).

**Evaluation.**

- **F2 is strong.** The worker stores each job's result against its job key, seasonal changes are recorded in `season_events`, and notifications pass through a durable outbox. Together with Operate's process history, this answers who changed what, when and why.
- **F1 relies on Camunda history and the traceability call activity.**
- **Shared weakness:** Camunda history is subject to the cluster's retention settings, so it is not a durable audit log.
- **Honesty cuts both ways:** audit records are personal data too (E4), so they also need a retention period.

**Design impact for Task 2.** Write key decisions (published, withheld, claim removed, update rejected) to an audit table owned by our services, with a defined retention period.

### E8 – Security and professional conduct

**The duty.** The BCS Code of Conduct requires members to have due regard for public health, privacy, security and wellbeing of others and the environment (BCS, 2022), and to carry out professional responsibilities with due care and diligence in accordance with the relevant authority's requirements while exercising professional judgement at all times (BCS, 2022).

**Evaluation.**

- **Credentials.** Camunda client credentials are loaded from a downloaded configuration file, never written into source, screenshots or GitHub (a rule the team set and kept). The remaining risk is that the credentials file sits on one member's laptop. For Task 2, use per-environment secrets and rotate them when the module ends.
- **Honest reporting.** The evidence distinguishes Python tests (55 passing), embedded route tests, accelerated fixtures and live runs, and lists what was **not** shown live: F1's 24-hour escalation, and real email delivery. Reporting limits as clearly as successes is the professional standard we are expected to meet. It also obliges us to keep evidence documents current: several still describe superseded states (model-consistency I-17).
- **Team process.** Implementation stays on reviewed branches until the group agrees to merge (Meeting 07, D1; PR #64). This protects `main`, but it currently means `main` under-represents the work (model-consistency I-04), so completing the agreed merge is a professional obligation before submission.

## 4. Trade-offs between i\* qualities

The LESP measures above are not free. The SR model's contributions make the trade-offs explicit:

| LESP measure | Helps | Hurts | Our decision |
|---|---|---|---|
| Mandatory allergen fields and validation (E1) | *Accurate product information* | *Fast listing*, *Low admin effort* | Accept: harm from wrong allergen data is severe and irreversible |
| Retry, then manual review of organic claims (E2) | *Trustworthy organic labelling* | *Fast listing* | Accept, but only the claim waits; the product can be published without it |
| Re-verification of certificates (E2, Task 2) | *Trustworthy organic labelling* | Platform cost | Accept: a claim that was true once is not true for ever |
| Checkout re-check of availability (E3) | *Accurate availability*, *Avoid overselling* | Checkout speed | Accept: legally required to avoid misleading customers |
| Identifiers only in process variables (E4) | Privacy | Readability in Operate | Accept: look up details from the catalogue when needed |
| Producer notified on timeout (E5) | Fairness to producers | *Low admin effort* (Administrator) | Accept: one extra message per rare event |

## 5. What Task 2 must include

The requirements below come directly from this evaluation. Each is linked to an issue in section 3 or to the model-consistency review.

1. Allergen snapshot on the order and dispatch note; producer accuracy declaration (E1).
2. Control body code on listings; scheduled certificate re-verification (E2).
3. Availability re-checked at checkout; "last updated" shown to customers; one agreed seasonal mechanism (E3, I-03).
4. Response timeouts on producer waits; identifiers only in process variables; defined retention periods; producer authentication and product ownership; corrected analysis §8 (E4).
5. Producer notified when a review is delayed or times out (E5).
6. A WCAG 2.2 AA producer interface with plain-language errors (E6, I-02).
7. A durable audit table with its own retention period (E7).
8. Managed secrets and the reviewed branches merged to `main` (E8, I-04).

## 6. Limitations of this evaluation

- **Legal positions are summarised from official guidance, not legal advice.** The ICO's guidance on automated decision-making is being updated after the Data (Use and Access) Act 2025, so E5 should be re-checked against the final guidance.
- **The implementation was evaluated from the integration candidate (PR #64)**, not from `main`. If that branch changes before merging, E3–E5 should be re-checked.
- **Accessibility (E6) has not been tested.** The verdict is based on the design, not on an audit.

## References

British Computer Society (BCS) (2022) *BCS Code of Conduct*. Available from: https://www.bcs.org/membership-and-registrations/become-a-member/bcs-code-of-conduct/ [Accessed 30 November 2026].

Cooley (2025) *New UK consumer law regime comes into force*. Available from: https://www.cooley.com/news/insight/2025/2025-04-14-new-uk-consumer-law-regime-comes-into-force [Accessed 30 November 2026].

Department for Environment, Food and Rural Affairs (Defra) (no date a) *Organic food: labelling and advertising rules*. Available from: https://www.gov.uk/guidance/organic-food-labelling-rules [Accessed 30 November 2026].

Department for Environment, Food and Rural Affairs (Defra) (no date b) *Organic produce: tests and inspections*. Available from: https://www.gov.uk/guidance/organic-produce-tests-and-inspections [Accessed 30 November 2026].

Digital Markets, Competition and Consumers Act 2024, s.225. Available from: https://www.legislation.gov.uk/ukpga/2024/13/section/225 [Accessed 30 November 2026].

Food Standards Agency (no date a) *Allergen information for non-prepacked foods best practice: distance selling and pre-ordering*. Available from: https://www.food.gov.uk/business-guidance/allergen-information-for-non-prepacked-foods-best-practice-distance-selling-and-pre-ordering [Accessed 30 November 2026].

Food Standards Agency (no date b) *Food allergen labelling and information requirements technical guidance*. Available from: https://www.food.gov.uk/business-guidance/food-allergen-labelling-and-information-requirements-technical-guidance-part-3-guidance-for-businesses-providing-food-prepacked [Accessed 30 November 2026].

GOV.UK (no date a) *Understanding accessibility requirements for public sector bodies*. Available from: https://www.gov.uk/guidance/accessibility-requirements-for-public-sector-websites-and-apps [Accessed 30 November 2026].

GOV.UK (no date b) *Making your service accessible: an introduction*. Service Manual. Available from: https://www.gov.uk/service-manual/the-team/accessibility [Accessed 30 November 2026].

Information Commissioner's Office (ICO) (no date a) *A guide to the data protection principles*. Available from: https://ico.org.uk/media/for-organisations/uk-gdpr-guidance-and-resources/data-protection-principles/a-guide-to-the-data-protection-principles-0-0.pdf [Accessed 30 November 2026].

Information Commissioner's Office (ICO) (no date b) *Principle (e): storage limitation*. Available from: https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/data-protection-principles/a-guide-to-the-data-protection-principles/storage-limitation/ [Accessed 30 November 2026].

Information Commissioner's Office (ICO) (no date c) *Rights related to automated decision making including profiling*. Available from: https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/individual-rights/individual-rights/rights-related-to-automated-decision-making-including-profiling [Accessed 30 November 2026].

Information Commissioner's Office (ICO) (no date d) *Automated decision-making, including profiling*. Available from: https://ico.org.uk/for-organisations/adm/ [Accessed 30 November 2026].

Regulation (EC) No 178/2002, Article 18 (as retained in UK law). Available from: https://www.legislation.gov.uk/eur/2002/178/article/18 [Accessed 30 November 2026].

