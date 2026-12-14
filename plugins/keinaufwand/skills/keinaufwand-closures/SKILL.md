---
name: keinaufwand-closures
description: Close a keinaufwand studio or school for holidays (Ferien, Feiertage), cancel a single class date, or enter a staff member's absence. Use when the user says the studio is closed on certain days, a class is cancelled (fällt aus), they're on vacation, or asks which classes run during a holiday.
---

# Holidays, cancelled dates and absences

Follow the `keinaufwand` skill's ground rules: call `api_describe` with the resource before writing, look IDs up with `api_read`, confirm before any `api_send` or `api_delete`, pass an `idempotency_key` on every `api_create` and `api_send`, and write customer-facing text in the account's language (German by default).

## Close a location for a period (Ferien, Feiertag)

1. `api_read locations` to pick the location(s); a closure for "the studio" may mean every active location, so ask.
2. Check existing holidays to avoid duplicates: `api_read holidays { "location_id": …, "from": "<start>", "to": "<end>" }`.
3. Show the plan: name, dates, locations, and the classes that won't run (`api_read sessions { "location_id": …, "date": { "from": …, "to": … } }`). Ask whether any class should keep running; those go into `session_ids`.
4. `api_create holidays` per location: `location_id`, `name` (in the account's language, e.g. "Sommerferien"), `all_day: true`, `starts_at` and `ends_at` as dates, optional `session_ids`. Idempotency key: `holiday-<location>-<start>-<end>-<random>`.
5. Holidays send no messages. Appointments already booked in that period stay; list them (`api_read appointments { "from": …, "to": … }`) and ask whether to decline them (see `keinaufwand-bookings`).

## Cancel one class date

- `api_create occurrences { "session_id": …, "date": "2027-03-04", "disabled": true }`. A date that has a row already comes back as it is; then `api_update occurrences/<id> { "disabled": true }`.
- Nobody is emailed and bookings on that date stay. Check `confirmed_appointments_count` on the answer, and offer to tell or decline those customers.
- Undo: `api_update occurrences/<id> { "disabled": false }`.

## Staff absence

`api_create holidays` with `resource_id` instead of `location_id` (`api_read resources` for the id). During an absence the person can't be booked. Absences synced from a calendar (`calendar_connection_id`) are changed in that calendar.

## Remove a holiday

`api_delete holidays/<id>` after confirming; classes run again on those dates.
