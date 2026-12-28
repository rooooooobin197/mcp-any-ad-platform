# Several platforms in one server

One connector and one sign-in for many platforms, using FastMCP's mounting:

```python
import dv360_server, ttd_server          # each defines its own `mcp`

mcp = FastMCP("programmatic", auth=auth, instructions=(
    "If the user does not say which platform, ask before calling a data tool. "
    "Platforms calculate spend differently: always say which one a number comes from."))
mcp.mount(dv360_server.mcp, namespace="dv360")   # tools become dv360_*
mcp.mount(ttd_server.mcp, namespace="ttd")       # tools become ttd_*
```

**Lessons**
- Import the child servers in local mode; the parent owns sign-in.
- Each child must still check the allow-list on every call.
- The parent's sign-in must request every scope the children need.
- Do not copy the child files by hand if you can avoid it. A shared package stays in step; copies drift.
