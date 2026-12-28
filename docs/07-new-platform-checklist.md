# Checklist for a new platform

**Access**
- [ ] API docs found, and the terms allow this use
- [ ] Approval needed? (developer token, app review, partner programme) Apply now, it takes longest
- [ ] Sign-in type: per user, or one shared token? Who will see what?
- [ ] One manual API call works (curl or a script)

**Build**
- [ ] Copy `template/`, replace the three PLATFORM sections
- [ ] `list_accounts` first, then entities, then performance
- [ ] Read-only enforced in the request function
- [ ] IDs, dates and choices validated
- [ ] Timeouts, pagination, rate limits
- [ ] A test that runs offline, for your parsing and maths

**Verify**
- [ ] Compare one week of one account with the platform's own screen: spend, impressions, clicks
- [ ] Try a wrong ID and an account you have no access to
- [ ] Try signing in with an email that is not allowed

**Ship**
- [ ] No secrets in Git
- [ ] Hosted, HTTPS, allow-list set
- [ ] Note when tokens and API versions expire

## A prompt to get a first draft

> Build a read-only MCP server for <platform> in Python with FastMCP, following `template/server.py`.
> Read the current API docs at <link>. Tools: list accounts, list campaigns, performance by date range.
> Use <auth type>. Do not add any tool that writes. Add an offline test.

Then check every endpoint and field name against the docs. AI drafts often invent them.
