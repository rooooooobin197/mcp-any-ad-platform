# The Trade Desk

- **API:** TTD GraphQL API (access and docs come from your TTD account team)
- **Sign-in:** one shared API token in a `TTD-Auth` header; your server adds user sign-in and allow-list
- **Hierarchy:** partner > advertiser > campaign > ad group

**Tools:** `list_advertisers`, `list_campaigns`, `list_ad_groups`, `get_performance`, `get_breakdown`,
`get_reach_frequency`

**Lessons**
- GraphQL reporting fields answer in seconds, so there is no need to create or schedule reports.
- Accept only documents that start with `query`. Escape every value placed in a query
  (`json.dumps`).
- Ask for several entities in one request with aliases.
- Errors can arrive as HTTP 400 with a JSON body: read it.
- Honour `Retry-After` on 429.
- State that days are UTC if you query them that way, and which spend metric you use.
