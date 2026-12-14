---
name: keinaufwand-schedule
description: Set up or change a weekly class schedule (Stundenplan) in keinaufwand. Covers group classes (sessions), their locations and products, times, weekdays, seats, trial spots, ages and levels. Use when the user wants to add, move, rename or end classes, copy a timetable into keinaufwand, or list what runs when.
---

# Class schedule

Follow the `keinaufwand` skill's ground rules: call `api_describe` with the resource before writing, look IDs up with `api_read`, confirm before any `api_send` or `api_delete`, pass an `idempotency_key` on every `api_create` and `api_send`, and write customer-facing text in the account's language (German by default).

A class (`sessions`) is a product (`products`, a `grouped` one) held at a location (`locations`). It runs weekly or every other week on one weekday (`type` `recurring`), or once on a date (`single`).

## Read the current schedule

- `api_read sessions { "status": "active", "limit": 100 }`; add `location_id` or `product_id` to narrow it.
- What runs on a day: `{ "date": "2027-03-04" }`; this skips holidays and cancelled dates. For a period: `{ "date": { "from": "…", "to": "…" } }`; this lists each class once, not its dates, so for classes every other week (`interval: 2`) check the single days.
- Present it as a weekly grid by weekday (`day_id`: Sunday 0 … Saturday 6), with times, location and product names (from `api_read locations` and `products`). Two locations can share a name; add the street then.

## Add classes

1. Find the location and the product: `api_read locations { "status": "active" }`, `api_read products`, keeping those with `product_type` `grouped`. A class needs a `grouped` product; if it's missing, create it with `api_create products` after the user confirms its name and group (`product_group_id` or `product_group_attributes: { name }`).
2. Turn the user's timetable into a list of classes and show it as a table: weekday, start–end, location, product, first date, interval, seats. Ask about anything missing. `start_date` is required. A recurring class runs from the first `day_id` weekday on or after `start_date`, so use the date the user names or today for "from now".
3. Create one class per row with `api_create sessions`: `location_id`, `product_id`, `type`, `day_id`, `start_time`, `end_time` (`HH:MM`), `start_date`, and the optional fields the user gave. Use one idempotency key per row, e.g. `session-<location>-<product>-<day>-<start>-<random>`.
4. Read the list back and confirm it matches.

## Change or end classes

- `api_update sessions/<id>` with only the changed fields.
- Changing time, weekday, interval, start date or product of a class with bookings ends the old class and **returns a new one with a new id**. Tell the user, and use the new id afterwards.
- End a class with `end_date`. `api_delete` on a class that has any appointments, declined ones included, archives it instead: one that has started ends yesterday and its bookings after today are declined; one that hasn't started is never held and all its bookings are declined. Confirm first and say how many future bookings it has (`api_read appointments { "from": "<today>" }`, matched by `session_id`).
- For one cancelled date or a closure, use the `keinaufwand-closures` skill.
