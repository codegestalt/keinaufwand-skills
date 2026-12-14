---
name: keinaufwand
description: Ground rules for working in a keinaufwand account through the keinaufwand MCP api_* tools (api_describe, api_read, api_create, api_update, api_delete, api_send). Use whenever the user asks anything about their keinaufwand studio or school (classes, bookings, customers, events, website, invoices, staff, settings) and no more specific keinaufwand skill fits, and read it before the first keinaufwand write in a conversation.
---

# Working in keinaufwand

keinaufwand runs studios and schools: classes, bookings, customers, events, websites and billing. Its MCP server reaches the account the user picked when connecting, through the REST API version `2026-07-02`. Paths are relative: `sessions`, `sessions/12`.

| Tool | Use |
| --- | --- |
| `api_describe` | Without a resource: every endpoint this connection reaches, with its permission, and which writes are sends. With one (`api_describe { "resource": "sessions" }`): each write's params, its fields, filters, their allowed values (`filter_values`) and what each means. |
| `api_read` | GET a list or record. `params` holds filters, `page`, `limit` (20 by default, at most 100), `expand`, `updated_since`. |
| `api_create`, `api_update`, `api_delete` | POST, PATCH, DELETE. Params go at the top level of `body`. |
| `api_send` | Writes that email someone or change the books; the other tools refuse them. It's there only if the user granted a send permission when connecting: without it, tell them to reconnect and tick it. |

## Ground rules

1. **Know who you are, then describe before you write.** Read `me` (`api_read { "path": "me" }`) once per conversation: the account, the user's role and the permissions this connection has. Call `api_describe` once per conversation, and with the resource before writing to it. Use only the fields and filter values it lists. If it doesn't list an endpoint, the connection can't reach it; say so instead of trying.
2. **Look up IDs** with `api_read` (use `search`, `location_id` and similar filters). Never guess an ID or reuse one from another account. If several records match, ask which one.
3. **Confirm first** before every `api_send`, every `api_delete`, and any change customers will see or receive (a published post, a cancelled class date). Show exactly what will happen: which records, who gets an email, dates and amounts. Then wait for a clear yes. A broad request ("invite the team") is not approval for each send. Batch confirmations: list everything, then get one yes for that list.
4. **Idempotency keys.** Pass an `idempotency_key` on every `api_create` and `api_send`, and make a new one for every action the user asks for, with a random part (e.g. `holiday-loc4-7f3a`). Don't build it from the content alone: asked for the same thing again later, you'd send the old key. (An import's keys per row are the exception: a rerun should send the same ones.) Send the same key with the same body only to retry a call whose answer didn't arrive; nothing happens twice. `replayed: true` in an answer means this call did nothing new: it's the first call's answer, so don't report it as done again.
5. **Formats.** Dates and times are ISO 8601 in the extended form: `2027-02-01`, `2027-02-01T18:30:00+01:00`. Class times are `HH:MM` in the account's time zone. Amounts are `{ "cents": 4500, "currency": "CHF" }`.
6. **Lists include archived, unpublished and cancelled records**, each with its flag. Filter (`status`, `published`, …) or check the flag before you report or change anything. Page through with `page` until `meta.pagination.next` is null (on the last page `meta.pagination.limit` shows that page's size, not the limit you asked for).
7. **Deleting.** Many records are archived instead (`archived: true`): products, locations, staff, customers with history.

## Language

Accounts default to German. Reply in the user's language. Write what customers see (titles, posts, holiday names, email text) in the account's language: read `settings` (`locale`, and `term_of_address`: `formal` for "Sie", `informal` for "Du"). Ask when that differs from the user's language and the choice isn't clear. Common German terms: Kurs/Stunde (class, `session`), Angebot (offer), Standort (location), Ferien/Feiertag (holiday), Termin (appointment), Probetraining (trial), Anmeldung (registration, `enrollment`), Warteliste (waiting list), Kunde/Interessent (customer/lead), Rechnung (invoice), Mitarbeiter (staff member, `resource`).

## Errors

- `403 INSUFFICIENT_SCOPE`: the connection lacks a permission (`details.required_scope`). Tell the user which one. They grant it by reconnecting keinaufwand in their assistant and ticking it on the consent screen. Their own role is the ceiling.
- `403 FORBIDDEN`: their role may not do this, or a send was attempted outside `api_send`.
- `422 IDEMPOTENCY_KEY_REUSED`: nothing was done. The key was used before, and its record was changed or deleted since, or the body differs. Read the record and tell the user what is there; if they want it made anew, use a new key.
- Other `400`/`422`: fix the params named in `details` and retry; don't loop.
- `409`: explain the reason in the message, and offer to archive where that's possible.
- `429 RATE_LIMITED`: at most 20 sends per connection per clock hour, refused ones included. Wait for `Retry-After` and tell the user. Count your own sends too and plan bulk sends within 20 an hour; don't rely on the 429 to stop you.
- `500`: report the `request_id`; don't retry a send blindly (reuse the idempotency key if you do).

Reference: https://keinaufwand.com/api · Guide: https://keinaufwand.com/en/help/developers/api
