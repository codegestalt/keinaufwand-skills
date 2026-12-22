---
name: keinaufwand-events
description: Create keinaufwand event listings (workshops, camps, seminars, courses with dates), register customers for them (Anmeldung) and run an event's waiting list (Warteliste). Use when the user wants to add or change an event or its dates and price, open or close registration, change what the registration form asks, cancel or delete an event, list who is registered, register a customer, decline a registration, or turn on or notify an event's waiting list.
---

# Events and registrations

Follow the `keinaufwand` skill's ground rules: call `api_describe` with the resource before writing, look IDs up with `api_read`, confirm before any `api_send` or `api_delete`, pass an `idempotency_key` on every `api_create` and `api_send`, and write customer-facing text in the account's language (German by default).

An event (`event_details`) is the description; each run of it is an event listing (`events`) with its parts (`event_parts_attributes`: `title`, `starts_at`, `ends_at`), price, address and registration settings. Registrations are `enrollments`.

## Create or change a listing

1. `api_read event_details` to find the event; create one with `api_create event_details` if needed.
2. `api_create events` with `event_detail_id`, `title`, `event_parts_attributes` (one per day or part), `price` (`{ "cents": 12000, "currency": "CHF" }`, or `price_id` from the event's prices, or `null` for free), `open_for_enrollment`, `enrollment_deadline_at`, `address_attributes`.
3. Change parts with `api_update events/<id>`: keep a part by sending its `id`, remove one with `"_destroy": true`.
4. Cancel with `"canceled": true`. That sends nothing, so ask whether registered customers should be told. Delete (`api_delete`) only listings without registrations.

## Questions in the registration form

The form always asks for the personal details. `form_fields` on `event_details` decides what else it asks: `default` (the account's questions, `custom_form_inputs` in `settings`), `custom` (the event's own) or `none`.

`api_update event_details/<id>` with `"form_fields": "custom"` and `custom_form_inputs_attributes`: the whole list in order, each `{ "label", "input_type", "required", "options" }`. `input_type` is `text`, `textarea` or `radio` (at least two `options`, always required). Read the event first and send the `id` of every question to keep: one left out is removed, or hidden if it has answers.

A listing's `enrollment_form_url` is the address of its form, to link from a website; it takes registrations only while `open_for_enrollment` is true and the deadline hasn't passed.

## Cover image

`image` on `api_create event_details` or `api_update event_details/<id>`: a JPEG or PNG of up to 5 MB, as `{ "data": "<base64>", "filename": "cover.jpg" }` for a few kilobytes, or `{ "upload_id": "…" }` for a larger file sent through an upload link (`keinaufwand-website`, "Images and files"). `"image": null` removes it. `image_url` shows its sizes a few seconds later.

## Delete an event

`api_delete event_details/<id>` deletes the event with its listings, prices and waiting list, and takes its page off the website. An event with a listing that has registrations, or a price on an invoice, stays (`409`). Confirm first: name the event and how many people wait for it (`api_read waitlist_entries { "event_detail_id": … }`); they aren't told.

## Who is registered

`api_read enrollments { "event_id": …, "limit": 100 }`; `status` is `open`, `confirmed` or `declined`.

## Register a customer

Registering is a send. It always notifies the account owner and invoices a paid listing; the customer is emailed only with `send_message: true`.

1. Find the customer and listing. Listings closed for registration still take them here.
2. Check the event's questions. Required questions need answers in `custom_form_values_attributes: [{ "custom_form_input_id": …, "value": "…" }]`. A customer without a billing address needs `address_attributes`.
3. Show the user: customer, listing, price and `collection_method` (one of the account's payment methods except card; the first when left out), and whether the customer gets the email. Wait for a yes.
4. `api_send` POST `enrollments` with `event_id`, `customer_id`, the above, and an `idempotency_key` such as `enroll-<event>-<customer>-<random>`.

## Waiting list

People can wait for an event's next listing: the event's `waitlist_active` turns it on, and its website page and website forms then let visitors join. `api_read waitlist_entries { "event_detail_id": … }` lists who waits (`meta.pagination.count` is how many).

Once a listing takes registrations, notify them. That's a send:

1. Show the user the event, its open listings and how many wait, and wait for a yes. Everyone who signed up before the newest open listing gets one email (the account's Anmeldung offen template) and comes off the list; those already registered come off without an email.
2. `api_send` POST `waitlist_entries/notify` with `event_detail_id` and an `idempotency_key` such as `notify-<event>-<listing>-<random>`. It answers how many were emailed (`notified`), and `409` while no listing takes registrations.

## Decline a registration

`api_update enrollments/<id> { "status": "declined" }` sends nothing and leaves its invoice as it is. Point the user to the invoice (`keinaufwand-billing`) if it should be voided.
