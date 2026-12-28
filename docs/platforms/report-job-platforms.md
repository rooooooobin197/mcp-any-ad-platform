# Platforms that only run report jobs

Many DSPs and ad networks have no instant statistics. The flow is:

```
get token > create query > start report > poll status > download CSV > parse
```

**Tools:** `list_clients`, `get_report_fields`, `get_report`, `get_summary` (with the previous period
for comparison)

**Lessons**
- Poll with an interval and a deadline; stop on `failed`.
- A report can take minutes. Check your AI app's and proxy's timeouts. If it can exceed them, split
  into `start_report` and `get_report_result` tools.
- This creates objects in the platform, so it is not strictly read-only. Say so.
- Keep client mappings (name, ID, currency multiplier, markup) in a config file **outside Git**.
  They are commercial information.
- Apply markups and currency conversion in code and say in the instructions what `spend` includes.
