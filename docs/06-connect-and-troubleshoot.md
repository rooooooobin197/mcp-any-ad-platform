# Connecting AI apps

**Claude (web and desktop):** Settings > Connectors > Add custom connector > paste
`https://mcp.example.com/mcp` > Connect > sign in.

**Claude Code:**

```bash
claude mcp add --transport http my-ads https://mcp.example.com/mcp
```

Then run `/mcp` to sign in.

**Local server:**

```bash
claude mcp add my-ads -- /path/to/.venv/bin/python /path/to/server.py
```

**Other clients:** add an HTTP MCP server with the URL. If the client has no built-in sign-in:

```json
{"mcpServers": {"my-ads": {"command": "npx", "args": ["-y", "mcp-remote", "https://mcp.example.com/mcp"]}}}
```

# Troubleshooting

| Symptom | Likely cause |
|---|---|
| `redirect_uri_mismatch` | The URI in the OAuth client differs from `BASE_URL` + `/auth/callback` |
| Signed in but "not allowed" | Email missing from the allow-list |
| 403 from the platform | That login has no access, or the API or scope is not enabled |
| Works locally, fails on the server | CRLF in `.env`, or a variable missing |
| Old token keeps being used | An environment variable overrides `.env`; load with `override=True` |
| Request dies at about 60 s | Proxy or load balancer timeout |
| Google Ads errors on a client account | Missing `login-customer-id` of the manager account |
| Numbers differ from the UI | Time zone, attribution window, currency, or a status filter |
