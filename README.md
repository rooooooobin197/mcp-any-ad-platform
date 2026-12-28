# MCP any Ad Platform

How to build an MCP server for an ad or marketing platform, so that you can ask Claude (or any
MCP client) "what did we spend last week and which campaigns are pacing behind?" and get the answer
from the platform's own API.

This guide is distilled from servers we built and host for Google Tag Manager, Google Analytics 4,
Google Ads, Display & Video 360, The Trade Desk, LinkedIn Ads, Looker Studio and a report-job based
DSP, plus one server that combines several of them. It contains no keys, accounts or client data.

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

## Quick start (no API keys needed)

```bash
git clone https://github.com/rooooooobin197/mcp-any-ad-platform.git mcp-any-ad-platform
cd mcp-any-ad-platform/template
python -m venv .venv
.venv/bin/pip install -r requirements.txt        # Windows: .venv\Scripts\pip
.venv/bin/python test_server.py                  # Windows: .venv\Scripts\python
claude mcp add my-ads -- "$PWD/.venv/bin/python" "$PWD/server.py"
```

Ask Claude "list my ad accounts". It answers from sample data. Now follow the guide to point it at a
real platform.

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

## License

[MIT](LICENSE)
