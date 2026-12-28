# LinkedIn Ads

- **API:** LinkedIn Marketing API (`https://api.linkedin.com/rest/`)
- **Approval:** your LinkedIn app needs Advertising API access
- **Scopes:** `r_ads`, `r_ads_reporting`
- **Sign-in:** OAuth once, then a shared refresh token on the server
- **Hierarchy:** ad account > campaign group > campaign > creative

**Tools:** `list_ad_accounts`, `list_campaign_groups`, `list_campaigns`, `list_creatives`,
`get_performance`

**Lessons**
- Send the `LinkedIn-Version` header (YYYYMM) and `X-Restli-Protocol-Version: 2.0.0`. Versions are
  retired after about a year, so make it a setting.
- The query syntax needs `( ) : ,` left unencoded while the URNs inside are encoded.
- Refresh the access token on 401. The refresh token itself lasts about a year.
- Performance comes back with URNs; look up campaign and targeting names separately.
- Demographic splits are approximate and small rows are dropped.
