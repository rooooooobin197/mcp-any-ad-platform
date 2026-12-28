# Display & Video 360

- **APIs:** Display & Video 360 API (entities) and Bid Manager API (reports)
- **Sign-in:** each user's Google login
- **Scopes:** `display-video` and `doubleclickbidmanager`. Neither is a read-only scope, so your code
  has to enforce read-only
- **Hierarchy:** partner > advertiser > campaign > insertion order > line item; creatives sit under
  the advertiser

**Tools:** `list_partners`, `list_advertisers`, `list_entities`, `get_entity`,
`list_line_item_targeting`, `list_saved_reports`, `read_saved_report`

**Lessons**
- There is no instant stats endpoint: numbers come from Bid Manager reports. A strictly read-only server
  reads the latest run of reports people already saved; otherwise it must create and run a query.
- Always return the report's data dates, so old data is not read as current.
- The report CSV ends with a totals row, a blank line and a footer. Parse them out, or the model will
  double count.
