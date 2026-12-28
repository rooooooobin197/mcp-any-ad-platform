# Looker Studio (Data Studio)

- **API:** Looker Studio API
- **Sign-in:** each user's Google login
- **Scope:** `https://www.googleapis.com/auth/datastudio`
- **Also needed:** a Google Workspace admin must authorise your OAuth client ID under domain-wide
  delegation

**Tools:** `search_assets`, `get_permissions`, `add_access`, `remove_access`, `trash_asset`,
`restore_asset`

**Lessons**
- The API lists reports and data sources and manages sharing. It **cannot read charts or numbers**.
  Say so in the instructions and send the user to the report link or to the data source's own API.
- All writes use the preview and confirm code from [safety rules](../04-safety.md). Permanent delete is
  left out on purpose.
