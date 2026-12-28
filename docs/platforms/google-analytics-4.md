# Google Analytics 4

- **APIs:** Analytics Admin API (accounts, properties, streams, key events) and Analytics Data API
  (reports, realtime, metadata)
- **Sign-in:** each user's Google login
- **Scope:** `https://www.googleapis.com/auth/analytics.readonly`
- **Hierarchy:** account > property > data stream

**Tools:** `list_properties`, `get_property`, `list_key_events`, `get_metadata`, `run_report`,
`run_realtime_report`

**Lessons**
- `get_metadata` is essential: custom dimensions and metrics differ on every property.
- Conversions are called key events.
- Return totals, currency, time zone, whether the data is sampled, and the quota left.
- Let filters and ordering pass through as the API's JSON; show examples in the docstring.
