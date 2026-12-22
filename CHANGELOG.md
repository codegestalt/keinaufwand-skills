# Changelog

## 0.4.11

- Events: read and set what an event's registration form asks (`form_fields`, `custom_form_inputs_attributes`), and link the form (`enrollment_form_url`).

## 0.4.10

- README: claude.ai and Claude Desktop add keinaufwand from Claude's connector directory.

## 0.4.9

- The portable `plugin.json` keeps only what every client reads: the ChatGPT directory listing is no longer part of the package.

## 0.4.8

- Events: delete an event (`event_details`) with its listings, prices and waiting list, unless a listing has registrations or a price is on an invoice.

## 0.4.7

- Billing: revenue by offer, event and fees for a year (`reports/product_revenues`).

## 0.4.6

- Idempotency keys: a new one with a random part for every action, the same one only for retries; what `replayed: true` and `422 IDEMPOTENCY_KEY_REUSED` mean.
- ChatGPT package: the mass deletion test case also covers a studio where every customer has booked.

## 0.4.5

- ChatGPT package: the demo video, and test cases that match the review studio.

## 0.4.4

- Events: an event's waiting list (`waitlist_active`), and notifying it once a listing takes registrations (`api_send` POST `waitlist_entries/notify`).
- Bookings: waiting list entries name an offer (`offer_id`) or an event (`event_detail_id`), and are added and listed by either.

## 0.4.3

- Website: offer and location pages take their cover image (`image`), and websites their banner images, favicon and logo, in base64 or through an upload link.

## 0.4.2

- Events: an event (`event_details`) takes its cover image as `image`, in base64 or through an upload link, as posts do.

## 0.4.1

- Website: blog categories (`post_categories`), and a post's `post_category_ids`.

## 0.4.0

- Website: posts take a cover image (`image`) and images and PDFs in their text (`rich_text_attachments`), in base64 or through an upload link (`uploads`) sent with curl.

## 0.3.3

- The plugin also comes in OpenAI's portable format (`plugin.json`, `mcp.json`, `assets/logo.png`) for the ChatGPT plugin directory.

## 0.3.2

- Ground rules: read `me` first for the account, the user's role and the connection's permissions.

## 0.3.1

- Ground rules: `api_send` is there only with a send permission; without it, the user reconnects and ticks it.
- Website: the form of address is `formal`/`informal`; drafts aren't on the website until published; set `published_at` when publishing an older draft.
- Billing: open amounts come from `amount_remaining`; group by `customer_id` with `expand: "customer"`.
- Schedule: a date range lists each class once, not its dates; locations can share a name.
- Customers: a few rows typed in chat need no column mapping; ask for a country code only with addresses.

## 0.3.0

- `api_describe` without a resource lists endpoints and permissions; each write's params come with a resource.
- Appointments expand their customer; locations have a `name`; post HTML needs no warning, since it's cleaned when saved.
- Deleting a booked class that hasn't started means it's never held. A recurring class starts on the first `day_id` on or after `start_date`.
- Dropped what the API's answers say anyway: which status code a mistake gets, and error message formats.
- Dropped repeats: what `api_describe` lists (fields, filters, optional params), and rules the ground-rules skill states once (send limit, idempotency keys, 409s).

## 0.2.0

- Gemini CLI extension (`gemini-extension.json`) with the MCP server and the skills; `scripts/install_skill.py gemini`.
- README: setup for Gemini CLI, VS Code and Grok.
- Skills tuned to how the API behaves: emails are unique per account, and post HTML should stick to the editor's tags.

## 0.1.0

- First release: the keinaufwand MCP server (`https://keinaufwand.com/mcp`) as a Claude Code and Codex plugin.
- Skills: `keinaufwand` (ground rules), `keinaufwand-schedule`, `keinaufwand-closures`, `keinaufwand-bookings`, `keinaufwand-events`, `keinaufwand-customers`, `keinaufwand-website`, `keinaufwand-billing`, `keinaufwand-staff`.
- `scripts/install_skill.py` copies the skills into Claude Code, Codex or OpenCode.
