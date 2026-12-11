---
name: keinaufwand-bookings
description: Manage appointments, trial requests (Probetraining) and waiting lists (Warteliste) in keinaufwand. Use when the user asks who is booked, wants to book, reschedule, confirm, decline or mark a customer as visited, answer open booking requests, or put customers on or take them off a waiting list.
---

# Bookings and waiting lists

Follow the `keinaufwand` skill's ground rules: call `api_describe` with the resource before writing, look IDs up with `api_read`, confirm before any `api_send` or `api_delete`, pass an `idempotency_key` on every `api_create` and `api_send`, and write customer-facing text in the account's language (German by default).

An appointment (`appointments`) is a `booking` or a `trial` (a first appointment, which makes the customer a lead). It's at an offer (`offer_id`, or `location_id` + `product_id`), and optionally in a group class's date (`session_id`) or with a staff member (`resource_id`). `status` is `open` (a request), `confirmed` or `declined`. Appointments aren't deleted; decline them.

## Read

- Upcoming: `api_read appointments { "from": "<today>", "to": "<date>", "limit": 100 }`, with `status`, `customer_id` or `resource_id` to narrow. Open requests: `{ "status": "open" }`.
- For customer names, add `"expand": "customer"`.

## Book or reschedule

1. Find the customer (`api_read customers { "search": "…" }`), the offer and, for a class, the session and its date.
2. **Silent** (no email): `api_create appointments` with `customer_id`, the offer, `start_time` and `end_time` (ISO 8601 with offset), `session_id` or `resource_id` as needed. It's confirmed and gets the account's reminders.
3. **With a confirmation email**: the same body plus `"send_message": true` (and optionally `message`), through `api_send` POST `appointments`, after the user confirms the customer and the time.
4. Reschedule: `api_update appointments/<id>` with the new `start_time` (and `end_time`, `session_id`, `resource_id`). It sends nothing; ask whether to tell the customer.

## Answer requests (confirm, decline, visited)

- Without an email: `api_update appointments/<id> { "status": "confirmed" }` (or `declined`, or `"visited": true/false`).
- With the reply or follow-up email: `api_send` PATCH `appointments/<id>` with the one change plus `"send_message": true`. `message` replaces the template text; without a template it's required. Combine nothing else with it.
- For several requests, list them (customer, offer, time) and get one yes for the list.

## Waiting lists

- `api_read waitlist_entries` to list them; `offer_id` or `event_detail_id` narrows them to one offer's or one event's list.
- Add: `api_create waitlist_entries { "customer_id": …, "offer_id": … }` (or `location_id` + `product_id`, or `event_detail_id` for an event's next listing, while the event's `waitlist_active` is on). No message is sent; a customer already waiting gets `200` with their entry.
- Remove: `api_delete waitlist_entries/<id>` after confirming. No message is sent either.
- When a place frees up, book the first waiting customer (above) and then remove their entry.
- An event's waiting list is told when registration opens: see `keinaufwand-events`.
