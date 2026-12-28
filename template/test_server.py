"""python test_server.py  (offline: no keys, no network)"""
import os

os.environ["API_BASE"] = ""
os.environ["MCP_MODE"] = "local"

import server as s

s.API_BASE = ""  # a filled-in .env must not send this test to a real platform

out = s.get_performance("1001", "2026-01-01", "2026-01-31")
row = out["rows"][0]
assert out["sample_data"] and (row["ctr_pct"], row["cpm"], row["cpc"], row["cpa"]) == (1.2, 8.55, 0.71, 14.25), row
assert s.with_rates({"impressions": 0})["ctr_pct"] is None
for bad in (("12/../x", "2026-01-01", "2026-01-02"), ("1001", "2026-02-01", "2026-01-01"),
            ("1001", "yesterday", "2026-01-01")):
    assert "error" in s.get_performance(*bad), bad

s.ALLOWED_DOMAINS, s.ALLOWED_EMAILS = {"example.com"}, set()
assert s.is_allowed("a@example.com", True)
assert not s.is_allowed("a@example.com", False) and not s.is_allowed("a@example.com.evil.test", True)
print("all checks passed")
