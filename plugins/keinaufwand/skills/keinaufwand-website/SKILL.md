---
name: keinaufwand-website
description: Publish or edit blog posts and change website content in keinaufwand. Covers posts, FAQs, page titles and descriptions (SEO), redirects, team pages and the people shown on them. Use when the user wants to write, publish, schedule, hide or fix a blog post, update FAQs, change a page's title or meta description, add a redirect, or update the team page.
---

# Website

Follow the `keinaufwand` skill's ground rules: call `api_describe` with the resource before writing, look IDs up with `api_read`, confirm before any `api_send` or `api_delete`, pass an `idempotency_key` on every `api_create` and `api_send`, and write customer-facing text in the account's language (German by default).

Changes go live right away. Treat publishing, unpublishing and deleting as customer-visible: show the final text and get a yes first. Images and documents are uploaded in the admin panel; the API takes no uploads.

## Blog posts (`posts`)

1. Draft the post in the account's language and with its form of address (`settings.term_of_address`: `formal` for Sie, `informal` for Du). Show the title and text to the user.
2. `api_create posts` with `title`, `body` as HTML (`p`, `h2`, `h3`, `strong`, `em`, `a`, lists and `blockquote`), `published: false` first, and optionally `slug`, `location_ids`, `product_ids`. Idempotency key: `post-<slug>`.
3. Give the user the post to review. A draft isn't on the website yet; it's under Blog in the admin panel. Once published it lives at `/blog/<slug>` on the website's domain (`api_read websites`).
4. Publish on their yes: `api_update posts/<id> { "published": true }`. `published_at` is the date shown: it's the creation time unless set, so set it to now when publishing an older draft, or to back- or future-date it. Hide with `published: false`.
5. Edit with `api_update` and only the changed fields.

## Other content

- **FAQs** (`faqs`): `title`, `body`, `position`.
- **Page titles and descriptions** (`route_settings`): the title and metadata of a website's pages. Read them first. A create for a page that has settings changes them, and a delete resets them to the defaults.
- **Redirects** (`redirects`): old path to new. Check existing ones first so you don't create loops.
- **Team page**: `staff_members` are the people shown on the website (not the staff who sign in; those are `resources`). `staff_teams` group them by location, and `staff_team_members` put a person on a team.
- **Product and location pages, documents**: can be changed and deleted, not created.
- **Website settings** (`websites`): read and update; new websites are added in the admin panel.
