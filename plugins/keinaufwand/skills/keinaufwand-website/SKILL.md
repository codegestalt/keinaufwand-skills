---
name: keinaufwand-website
description: Publish or edit blog posts and change website content in keinaufwand. Covers posts and their categories, FAQs, page titles and descriptions (SEO), redirects, team pages and the people shown on them. Use when the user wants to write, publish, schedule, hide or fix a blog post, sort posts into categories, update FAQs, change a page's title or meta description, add a redirect, or update the team page.
---

# Website

Follow the `keinaufwand` skill's ground rules: call `api_describe` with the resource before writing, look IDs up with `api_read`, confirm before any `api_send` or `api_delete`, pass an `idempotency_key` on every `api_create` and `api_send`, and write customer-facing text in the account's language (German by default).

Changes go live right away. Treat publishing, unpublishing and deleting as customer-visible: show the final text and get a yes first. Images can be uploaded (see below): a post's cover image and the images and PDFs in its text, offer and location pages' cover images, and a website's banner images, favicon and logo; an event's cover image too (`keinaufwand-events`). Documents and staff photos are uploaded in the admin panel.

## Blog posts (`posts`)

1. Draft the post in the account's language and with its form of address (`settings.term_of_address`: `formal` for Sie, `informal` for Du). Show the title and text to the user.
2. `api_create posts` with `title`, `body` as HTML (`p`, `h2`, `h3`, `strong`, `em`, `a`, lists and `blockquote`), `published: false` first, and optionally `slug`, `location_ids`, `product_ids` and `post_category_ids` (the account's categories, `api_read post_categories`). Idempotency key: `post-<slug>-<random>`.
3. Give the user the post to review. A draft isn't on the website yet; it's under Blog in the admin panel. Once published it lives at `/blog/<slug>` on the website's domain (`api_read websites`).
4. Publish on their yes: `api_update posts/<id> { "published": true }`. `published_at` is the date shown: it's the creation time unless set, so set it to now when publishing an older draft, or to back- or future-date it. Hide with `published: false`.
5. Edit with `api_update` and only the changed fields.

## Images and files

Files go up to 5 MB; an image is a JPEG or PNG, a favicon a PNG. A file param takes `{ "data": "<base64>", "filename": "cover.jpg" }`, or `{ "upload_id": "…" }`:

- **Small files** (a few kilobytes): base64 as `data`.
- **Larger files, with a shell**: `api_create uploads` with `filename` and `byte_size` (the exact size in bytes). Send the bytes with curl to the `upload_url` it answers, with its `upload_headers` and no other token: `curl -X PUT "<upload_url>" -H "Authorization: <upload_headers.Authorization>" -H "Content-Type: application/octet-stream" --data-binary @cover.jpg`. Then use its `id` as `upload_id` within the hour.
- **Larger files without a shell**: ask the user to add them in the admin panel.

**A post's cover image**: `image` on `api_create posts` or `api_update posts/<id>`; `"image": null` removes it. `image_url` shows its sizes a few seconds later.

**Page images**: `image` on `api_update product_pages/<id>` or `api_update location_pages/<id>` replaces the page's cover image. A page keeps one, so `null` is refused.

**Website images**: `hero_top_image` (main banner), `hero_bottom_image` (secondary banner), `favicon` and `logo` on `api_update websites/<id>`; `null` removes one. Without its own logo a website shows the account's.

**Images and PDFs in a post's text**: `api_create rich_text_attachments` with `{ "file": { … } }` answers `html`. Put that `html` into the post's `body` where the file belongs, unchanged, then create or update the post. Don't link images on other websites instead.

## Other content

- **Blog categories** (`post_categories`): `name`, `slug`, `position`, and its page's search engine title and description as `metadata_attributes` (`custom_title`, `custom_description`). A post can be in several; sending a post's `post_category_ids` replaces its list. Each website shows a category's posts at `/blog/kategorie/<slug>` (`/blog/category/<slug>` on an English website). Deleting a category keeps its posts.
- **FAQs** (`faqs`): `title`, `body`, `position`.
- **Page titles and descriptions** (`route_settings`): the title and metadata of a website's pages. Read them first. A create for a page that has settings changes them, and a delete resets them to the defaults.
- **Redirects** (`redirects`): old path to new. Check existing ones first so you don't create loops.
- **Team page**: `staff_members` are the people shown on the website (not the staff who sign in; those are `resources`). `staff_teams` group them by location, and `staff_team_members` put a person on a team.
- **Product and location pages, documents**: can be changed and deleted, not created. A page's cover image is under "Images and files".
- **Website settings** (`websites`): read and update; new websites are added in the admin panel.
