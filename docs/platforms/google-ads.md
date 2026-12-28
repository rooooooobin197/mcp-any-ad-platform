# Google Ads

- **API:** Google Ads API over REST (`https://googleads.googleapis.com/<version>`)
- **Sign-in:** each user's Google login
- **Scope:** `https://www.googleapis.com/auth/adwords`
- **Also needed:** API access for your Cloud project or a developer token; check Google's current
  access levels, a test-only level cannot read real accounts
- **Hierarchy:** manager (MCC) > customer > campaign > ad group > ad

**Tools:** `list_accounts`, `search` (GAQL), `get_resource_metadata`

**Lessons**
- One GAQL `search` tool covers almost all reporting and settings.
- `list_accounts` must also walk manager accounts and return the `login_customer_id` to send as the
  `login-customer-id` header.
- Money is in micros.
- Add a `LIMIT` if the query has none.
- Do not filter on status when totalling a past period: status is today's, so paused spend disappears.
- Allow only `listAccessibleCustomers`, `search` and `searchStream`.
- Google publishes its own open-source Ads MCP too: https://github.com/googleads/google-ads-mcp
