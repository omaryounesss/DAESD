# Customer ordering and inventory

Start **Place customer order** (process ID `customer-ordering`) in Tasklist. Choose a product and quantity, then choose the simulated payment outcome. Producers start **F2 Inventory and Seasonal Availability** to change stock.

Checkout validates stock and season, authorizes payment and reserves the requested units. If another order takes the available units before reservation, checkout voids the authorization and shows the rejection. On success checkout captures payment and queues one durable `f2-order-paid` message. The customer result confirms payment and queuing. Inventory processing can finish afterwards.

The inventory process consumes the reservation, deducts once per order ID, updates availability and sends any low-stock or out-of-stock notification. The shared worker retries queued messages. Local services record simulated payment and notification receipts.

## Deployment and rehearsal

Run commands from the repository root. Start the shared worker and local services using the F2 runbook. Deploy the checkout, inventory process, stock-status child and bound forms together with `python scripts/deploy_ordering.py`. Rebuild the horizontal checkout with `python scripts/build_ordering.py`.

Use a fresh cluster or retire the old inventory start subscriptions before deploying the renamed process on an existing cluster. Both process IDs can otherwise receive inventory messages. Finish running legacy instances before retiring the old deployment. Manual cancellation after reservation requires reconciliation against the payment receipt and purchase outbox.

Run `python scripts/verify_ordering_live.py --help` for the rehearsal arguments. It checks a successful purchase, decline, insufficient stock and last-item purchase, including stock levels, payments and notification receipts. The [7 December checkout rehearsal](../evidence/2026-12-07-f2-checkout.json) records all four cases as completed, including simulated payment and notification receipts.

