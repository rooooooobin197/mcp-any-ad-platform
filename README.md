# MCP any Ad Platform

How to build an MCP server for an ad or marketing platform, so that you can ask Claude (or any
MCP client) "what did we spend last week and which campaigns are pacing behind?" and get the answer
from the platform's own API.

This guide is distilled from servers we built and host for Google Tag Manager, Google Analytics 4,
Google Ads, Display & Video 360, The Trade Desk, LinkedIn Ads, Looker Studio and a report-job based
DSP, plus one server that combines several of them. It contains no keys, accounts or client data.

**Contents:** [Screenshots](#screenshots) · [Any platform?](#can-you-make-an-mcp-for-any-platform) ·
[How it works](#how-it-works) · [Quick start](#quick-start-no-api-keys-needed) ·
[Connect your platform](#connect-your-platform) · [Host it for a team](#host-it-for-a-team) ·
[Guide](#the-guide) · [Recipes](#platform-recipes) · [Troubleshooting](#common-problems)

## Screenshots

The starter server opened in the official
[MCP Inspector](https://github.com/modelcontextprotocol/inspector), running on its built-in sample data.

**Running a tool: the form on top, the answer below**

![get_performance run with sample data, showing spend, clicks, CTR, CPC and CPA](docs/images/result.png)

**The three tools an AI app sees**

![Tool list: get_performance, list_accounts, list_campaigns](docs/images/tools.png)

## Can you make an MCP for any platform?

**Yes, for any platform you can get data out of programmatically.** An MCP server is a small program
that turns functions into tools an AI can call. If you can write a function that fetches the data,
you can expose it. What limits you is the platform, not MCP:

| What the platform gives you | Can you build it? | Notes |
|---|---|---|
| Public API with OAuth per user | Yes, the best case | Each person sees only their own accounts |
| API with one token or service login | Yes | Everyone using your server sees what that token sees |
| API that only runs report jobs | Yes | Create, poll, download; slow |
| API behind an approval (developer token, app review, partner status) | Yes, after approval | Approval is often the longest step |
| API that covers only part of the product | Partly | Looker Studio: lists and sharing, but no chart numbers |
| No API, only CSV exports or email reports | Partly | Load the exports into a database and put the MCP on that |
| Only a web screen | Not recommended | Browser automation breaks often and may break the platform's terms |

Always read the platform's API terms before you build, and again before you let others use it.

## How it works

```
You ──> AI app (Claude, ...) ──> MCP server ──> Platform API
                 <── answer ──        <── JSON ──
```

1. The AI app asks the server which tools it has, with a description and the inputs of each.
2. You ask a question in plain words. The app picks a tool and fills in the inputs.
3. The server calls the platform's API with its own credentials and returns clean data.
4. The app writes the answer. It never sees your API token.

The server runs in one of two ways:

| Mode | Where it runs | Who it serves | Sign-in |
|---|---|---|---|
| Local (stdio) | Your own computer | You | None; the server holds your token |
| Hosted (HTTP) | A server behind HTTPS | Your team | Google, with an allow-list |

## What is in the starter

| Tool | Inputs | Returns |
|---|---|---|
| `list_accounts` | none | Ad accounts the server can read |
| `list_campaigns` | `account_id` | Campaign id, name and status |
| `get_performance` | `account_id`, `start_date`, `end_date` | Spend, impressions, clicks, conversions, CTR, CPM, CPC, CPA |

It already handles the parts that are easy to get wrong:
- **Read-only:** the only request it can send to the platform is a GET
- **Checked input:** IDs must be numbers, dates must be real and at most 366 days apart
- **Maths done in code:** CTR, CPM, CPC and CPA are computed by the server, not guessed by the model
- **Useful errors:** failures come back as `{"error": ...}` so the model can explain or retry
- **Allow-list when hosted:** signing in with Google is not enough to see data

Requirements: Python 3.10 or newer, and two packages (`fastmcp`, `python-dotenv`).

## Quick start (no API keys needed)

```bash
git clone https://github.com/rooooooobin197/mcp-any-ad-platform.git mcp-any-ad-platform
cd mcp-any-ad-platform/template
python -m venv .venv
.venv/bin/pip install -r requirements.txt        # Windows: .venv\Scripts\pip
.venv/bin/python test_server.py                  # Windows: .venv\Scripts\python
claude mcp add my-ads -- "$PWD/.venv/bin/python" "$PWD/server.py"
```

### Look at it without an AI app

With Node.js installed, run this in the `template` folder, then press the connect switch:

```bash
npx @modelcontextprotocol/inspector .venv/bin/python server.py   # Windows: .venv\Scripts\python
```

### Use it in Claude Desktop

Add this to `claude_desktop_config.json` (Settings, Developer, Edit Config), with your own full paths,
then restart the app:

```json
{
  "mcpServers": {
    "my-ads": {
      "command": "/full/path/template/.venv/bin/python",
      "args": ["/full/path/template/server.py"]
    }
  }
}
```

Ask Claude "list my ad accounts". It answers from sample data. Now follow the guide to point it at a
real platform.

## Connect your platform

Copy `template/.env.example` to `template/.env` and set:

```
API_BASE=https://api.yourplatform.com/v1/
API_TOKEN=your-token
```

Then edit the three sections marked `PLATFORM` in `server.py`:

1. **Sign-in:** `_auth_headers()` sends a Bearer token. Change it if your API expects something else.
2. **Sample data:** delete it once the real API answers.
3. **Tools:** change the paths and field names to match your API. The starter expects lists under
   a `data` key, and does not follow pagination, so add that if your API splits results into pages.

Good tool questions to ask yourself: would a marketer ask this? Is the answer small enough to read?
Does it say the currency and the date range?

`.env` holds your token. It is already in `.gitignore`; never commit it.

## Host it for a team

Set these in `.env` on the server, then run `server.py`:

| Variable | Meaning |
|---|---|
| `MCP_MODE` | `hosted` |
| `BASE_URL` | Public HTTPS address of the server |
| `PORT` / `HOST` | Where it listens (default `8000` on `127.0.0.1`) |
| `GOOGLE_CLIENT_ID` / `GOOGLE_CLIENT_SECRET` | Your Google OAuth client |
| `JWT_SIGNING_KEY` | A long random string |
| `ALLOWED_DOMAINS` / `ALLOWED_EMAILS` | Who may use it; at least one is required |

In the Google OAuth client, add `BASE_URL` + `/auth/callback` as a redirect URI. Example
[systemd](deploy/mcp.service) and [nginx](deploy/nginx.conf) files are included, and `/health`
answers `ok` for monitoring. Then add the server's `BASE_URL` + `/mcp` as a custom connector in your
AI app.

In hosted mode everyone on the allow-list shares the platform token, so they see whatever it can see.

## The guide

1. [How an MCP server works](docs/01-how-it-works.md)
2. [Authentication patterns](docs/02-authentication.md)
3. [Designing good tools](docs/03-tool-design.md)
4. [Safety rules](docs/04-safety.md)
5. [Hosting it for a team](docs/05-hosting.md)
6. [Connecting AI apps, and troubleshooting](docs/06-connect-and-troubleshoot.md)
7. [Checklist for a new platform](docs/07-new-platform-checklist.md)

## Platform recipes

| Platform | Sign-in to the platform | Access | Recipe |
|---|---|---|---|
| Google Tag Manager | Each user's Google login | Read and write | [gtm](docs/platforms/google-tag-manager.md) |
| Google Analytics 4 | Each user's Google login | Read | [ga4](docs/platforms/google-analytics-4.md) |
| Google Ads | Each user's Google login | Read | [google-ads](docs/platforms/google-ads.md) |
| Display & Video 360 | Each user's Google login | Read | [dv360](docs/platforms/display-video-360.md) |
| Looker Studio | Each user's Google login | Read, and sharing changes | [looker](docs/platforms/looker-studio.md) |
| The Trade Desk | One shared API token | Read | [trade-desk](docs/platforms/the-trade-desk.md) |
| LinkedIn Ads | One shared OAuth token | Read | [linkedin](docs/platforms/linkedin-ads.md) |
| Report-job DSPs | Service login | Read (creates report jobs) | [report-jobs](docs/platforms/report-job-platforms.md) |
| Several in one server | Mixed | Mixed | [combined](docs/platforms/combined-server.md) |

API versions, scopes and approval rules change often. Treat every version number here as an example
and check the platform's current documentation.

## Common problems

| What you see | Likely cause |
|---|---|
| The answers say `sample_data: true` | `API_BASE` is empty, or `.env` is not next to `server.py` |
| The AI app shows no tools | A path in the config is not a full path, or the app was not restarted |
| `401` or `403` from the platform | Wrong or expired token, or missing API approval |
| `Hosted mode needs: ...` | A required hosted setting is missing |
| Signed in, but "not allowed" | The email is not in `ALLOWED_DOMAINS` or `ALLOWED_EMAILS` |

More in [Connecting AI apps, and troubleshooting](docs/06-connect-and-troubleshoot.md).

## License

[MIT](LICENSE)
