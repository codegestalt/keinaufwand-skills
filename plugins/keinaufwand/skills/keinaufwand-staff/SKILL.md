---
name: keinaufwand-staff
description: Invite and manage staff members (Mitarbeiter) in keinaufwand. Covers adding a person (emails them an invitation), roles, who is bookable, which offers they give, and archiving people who left. Use when the user wants to invite or add a trainer or teacher, change someone's role or offers, make them bookable, or remove someone's access.
---

# Staff members

Follow the `keinaufwand` skill's ground rules: call `api_describe` with the resource before writing, look IDs up with `api_read`, confirm before any `api_send` or `api_delete`, pass an `idempotency_key` on every `api_create` and `api_send`, and write customer-facing text in the account's language (German by default).

Staff who sign in or are booked are `resources` (in the schedule area). The people shown on the website's team page are `staff_members`; see `keinaufwand-website`.

## List

`api_read resources { "status": "active" }`.

## Invite someone

Adding a person always emails them an invitation to sign in, so it's a send. It needs `settings:send` and `schedule:write`, and a free login in the plan.

1. Collect `name`, `email`, `role` (`staff` by default; `office` sees all bookings and customers, `admin` everything), `bookable`, and `offers` (`[{ "location_id": …, "product_id": … }]`; leave out `location_id` for online offers).
2. Check they aren't there already (`api_read resources`, compare emails).
3. Show the user the name, email, role and offers, and say an invitation email goes to that address. Wait for a yes.
4. `api_send` POST `resources` with `idempotency_key` `invite-<email>-<random>`.

## Change

- `api_update resources/<id>` with `role`, `bookable` or `offers` (the whole list). Changing role or bookable needs an admin.
- A signed-in person's `name` is their login's.

## Someone leaves

`api_update resources/<id> { "archived": true }` ends their access and frees the login; their appointments stay. Confirm first, and list their upcoming appointments (`api_read appointments { "resource_id": …, "from": "<today>" }`) so the user can rebook them. Deleting works only for someone without a login, invitation or appointments.
