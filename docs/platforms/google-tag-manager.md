# Google Tag Manager

- **API:** Tag Manager API v2
- **Sign-in:** each user's Google login
- **Scopes:** `tagmanager.edit.containers`, `tagmanager.edit.containerversions`, `tagmanager.publish`
  (use `tagmanager.readonly` for an audit-only server)
- **Hierarchy:** account > container > workspace > tags, triggers, variables

**Tools that work well**
- Read: list accounts, containers, workspaces, tags, triggers, variables; get one tag
- Suggest: inspect a public page for forms and buttons, then propose tracking options
- Build: click, form, custom event and GA4 ecommerce tracking, with `dry_run=True` by default
- Audit: unused triggers, broken references, paused or outdated tags
- Developer output: the `dataLayer.push` code the site needs

**Lessons**
- Preview before every write, and keep publishing as a separate, explicit step (a setting can turn it off).
- A naming convention in one place keeps generated containers tidy.
- Page inspection fetches user-given URLs: block private addresses.
- For form tracking, a `dataLayer` event is more reliable than a thank-you page trigger.
