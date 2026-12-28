# Designing good tools

The model is only as good as the tools you give it.

## Shape

- Follow the platform's hierarchy: `list_accounts` > `list_campaigns` > `get_performance`.
- Few, flexible tools beat one tool per endpoint. Where the platform has a query language (GAQL,
  GraphQL), one `search` tool plus one metadata tool covers a lot.
- Give an easy way to find IDs by name. People know names, APIs want IDs.

## Descriptions

Put in the docstring what a new colleague would need: allowed values, date format, whether the end
date is included, the time zone, the currency unit, and which tool to call first.

## Returns

- Return JSON with clear names: `spend`, not `metric_3`.
- Convert odd units (for example Google Ads micros: 1,000,000 = 1 currency unit), or say clearly that
  you did not.
- Compute CTR, CPM, CPC and CPA in code, from totals. Never average rates.
- Limit rows, and say when you cut (`truncated: true`). If you return the top N, add an "other" row so
  that rows plus other equals the total.
- State what the number means: currency, time zone, attribution, data date.

## Errors

Return errors the model can act on: `403: your login has no access to this account`. Do not return a
stack trace, and do not return an empty list when the call failed: the model will report zero spend.

## Robustness

- Set a timeout on every request.
- On HTTP 429, wait for `Retry-After` a limited number of times.
- Follow pagination, with a page cap.
- Some clients send a list as a JSON string or as `"a,b"`. Accept all three.
- Proxies often cut requests at about 60 seconds. Keep tools faster than that, or raise every timeout
  on the path.
