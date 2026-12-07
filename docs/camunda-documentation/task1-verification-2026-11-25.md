# Task 1 verification record — 25 November 2026

Historical implementation and verification record for the integration candidate (PR #64). The final checkout handoff is documented in [customer-ordering.md](customer-ordering.md).

## Changes made

- The horizontal ordering diagram, its forms, payment simulation, worker handlers and rebuild scripts are now version controlled together.
- Ordering deployment includes the stock-check child process and all six F2 forms. It no longer assumes those dependencies were previously deployed.
- The historical checkout used process ID `f2_customer_ordering`; the final repository contains one checkout definition, `place-order-horizontal.bpmn` (`customer-ordering`).
- Five embedded ordering tests cover successful low-stock purchase, last-item purchase, declined payment, insufficient stock and voiding authorization after a stock race.
- CI runs the Python suite, F1 routes, F2 routes/schema validation and certification registry/integration on Linux with Java 21. Reports are retained as workflow artifacts.
- The embedded F1 publication double now returns `listingStatus=Published`, matching the real shared worker. The F2 test deployment excludes the ordering compatibility copy. These fix failures exposed by the first CI run without weakening assertions.
- `scripts/verify_ordering_live.py` provides a repeatable native-task rehearsal using a new synthetic product each time. It checks stock, completed instances, simulated payment receipts and independent low/zero-stock notification receipts. It does not start a worker or reuse the earlier incomplete instance.

## Evidence distinctions

55 Python tests pass locally. The Java sources compile. Current CI results must be read from the linked workflow for the exact candidate commit; compiling is not an engine-test pass.

Embedded process tests use job-based substitutes for native user tasks and explicit service results. The certification integration suite uses the actual certification handler. Python tests exercise real SQLite business transactions and receipt stores with injected transports. These layers complement the historical native execution register; they do not establish that the latest deployment has completed a native Tasklist journey.

The earlier live ordering instance `2251799869186232` remains incomplete evidence. No successful checkout is inferred from deployment success, message acceptance or passing local tests.

## Subsequent verification

The [7 December checkout evidence](../evidence/2026-12-07-f2-checkout.json) records four completed scenarios and simulated payment and notification receipts. The historical 25 November checks above are distinct from that later native run.

The classroom payment and notification services are simulations. Real financial transactions, email/SMS, authenticated product ownership and production availability are not established by these results.
