---
name: keinaufwand-billing
description: Check open and overdue invoices, payments, subscriptions and reports in keinaufwand, and, with the money permissions, record payments, email invoices, or start, pause and cancel subscriptions. Use when the user asks who hasn't paid, what's due, how revenue or trial bookings look this month or year, or wants to record a payment, send a reminder invoice, or change a subscription.
---

# Invoices, payments and reports

Follow the `keinaufwand` skill's ground rules: call `api_describe` with the resource before writing, look IDs up with `api_read`, confirm before any `api_send` or `api_delete`, pass an `idempotency_key` on every `api_create` and `api_send`, and write customer-facing text in the account's language (German by default).

Reading needs `billing:read` (`reports:read` for reports) and an office or admin role. Anything that changes the books or emails an invoice is a send (`billing:send`) through `api_send`. Nothing here charges or refunds a card.

## Open and overdue invoices

- `api_read invoices { "status": "open", "limit": 100, "expand": "customer" }` and page through. It's overdue when `due_date` is before today. Narrow with `customer_id`, `from`, `to`.
- Report per customer (group by `customer_id`; names can repeat): number, date, due date, amount still open (`amount_remaining`), and days overdue. Amounts are in cents in the invoice's `currency`; format them as money (CHF 45.00).
- Payments: `api_read payments { "invoice_id": … }`; `kind` is `manual`, `import` or `stripe`.

## Reports (admins)

- `api_read reports/trials { "month": "2027-03" }`: trial requests by day, offer, location, class and channel, and how many converted.
- `api_read reports/deferred_invoices { "year": "2027" }` and `reports/revenue_reductions`: paged `data.rows` and the year's `data.totals` per currency.
- `api_read reports/product_revenues { "year": "2027" }`: what each offer, event and the fees brought in, net after discounts and without tax, with the part up to the year's end (`this_period_total`); all `data.rows` at once (`type`, `id`, `name`, `group_name`) and the year's `data.totals`. Use it for which offer earns the most.

## Changes (sends; confirm each)

Show invoice number, customer, amount and date, and wait for a yes.

- **Record a payment**: `api_send` POST `payments { "invoice_id": …, "amount": { "cents": … }, "date": "2027-03-04" }`.
- **Delete a payment** (manual or imported only): `api_send` DELETE `payments/<id>`.
- **Email an invoice**: `api_send` PATCH `invoices/<id> { "send_message": true }` (optional `message`). This opens a draft.
- **Change status** (e.g. `paid`, `uncollectible`, `void`): `api_send` PATCH `invoices/<id> { "status": … }`.
- **Subscriptions**: POST `subscriptions` starts one and invoices it. POST or DELETE `subscriptions/<id>/cancel` (`at`: `now` or `period_end`) cancels or undoes the cancellation. POST or DELETE `subscriptions/<id>/pause` pauses or resumes. Moving `current_period_end` is a send too.
- Correcting an invoice's contact or address is `api_update invoices/<id>` (needs `billing:write`, not a send).

At most 20 sends per hour per connection. For bulk work (e.g. recording 30 bank payments), tell the user it will take two hours or more.
