---
name: keinaufwand-customers
description: Find, add, import, update, merge-check, archive or clean up customers and leads (Kunden, Interessenten) in keinaufwand. Use when the user wants to import a customer list (CSV, spreadsheet, another tool), fix names, emails or addresses, find duplicates, mark leads as converted or lost, or archive old customers.
---

# Customers and leads

Follow the `keinaufwand` skill's ground rules: call `api_describe` with the resource before writing, look IDs up with `api_read`, confirm before any `api_send` or `api_delete`, pass an `idempotency_key` on every `api_create` and `api_send`, and write customer-facing text in the account's language (German by default).

Customers and leads are one resource (`customers`); a lead has `lead: true` and a `state` (`open`, `converted` or `lost`). Contact details are nested: `contact_attributes: { first_name, last_name, email, phone }`, `billing_address_attributes: { street, zip, city, country_code }`.

## Find

`api_read customers { "search": "…" }` matches name, email or phone. Page with `limit: 100` for full lists.

## Import

1. Read the file and map its columns to the fields above. Show the mapping and 3–5 sample rows. Ask about unclear columns, and about the country code (`CH`, `DE`, `AT`, …) if there are addresses. A few rows typed in chat need no mapping: split names at the last word (last name), and ask if that's unclear.
2. Find duplicates before creating: for each row, `search` by email (or phone, or name if neither). Report matches and ask whether to skip them, update them, or create them anyway.
3. Validate locally first: emails look like emails, no empty names, `country_code` is a two-letter ISO code. List the rows you'll skip and why.
4. Show the totals (to create, to update, to skip) and wait for a yes.
5. Create each with `api_create customers` (`state: "converted"` for customers, `lead: true` + `state: "open"` for leads, `inbound_channel` and `note` if given). Use an idempotency key per row such as `import-<file>-<row>` so a rerun doesn't duplicate. Creating customers sends no email.
6. Collect the `422` errors per row and report them at the end. Don't stop the whole import for one bad row.

## Clean up

- **Duplicates**: group by email, then by normalized name + phone. Show each group. The API has no merge; offer to archive the extra records, keeping the one with bookings or invoices.
- **Fix fields**: `api_update customers/<id>` with only the changed nested fields.
- **Leads**: `state: "converted"` or `"lost"`.
- **Remove**: `api_delete customers/<id>`, or `"archived": true` for customers with appointments, registrations, subscriptions or invoices. Confirm the list first; deleting can't be undone.

Staff connections see only the customers booked with them and can't add customers.
