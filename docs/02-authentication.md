# Authentication patterns

There are two separate questions. Do not mix them up.

1. **Who may use my MCP server?**
2. **Whose credentials does the server use to call the platform?**

## Pattern A: each user's own login (use it when you can)

The user signs in to your server with the platform's identity (for Google products, Google OAuth).
Each API call uses that user's token, so platform permissions do the access control for you.

```python
from fastmcp.server.auth.providers.google import GoogleProvider

auth = GoogleProvider(
    client_id=..., client_secret=..., base_url="https://mcp.example.com",
    jwt_signing_key=...,
    required_scopes=["openid", "https://www.googleapis.com/auth/userinfo.email",
                     "<the product scope>"],
    extra_authorize_params={"prompt": "consent select_account"})
```

```python
from fastmcp.server.dependencies import get_access_token
token = get_access_token()     # the caller's token: token.token and token.claims
```

Build a **new API client for every call** from that token. A client cached across calls can serve one
user's data to another.

### Google Cloud setup

1. Create a Cloud project and enable the product's API.
2. Set up the OAuth consent screen (Internal if everyone is in your Workspace).
3. Create an OAuth client of type **Web application**.
4. Add the redirect URI `https://<your-host>/auth/callback`. It must match exactly, including any
   path prefix.
5. Add the scopes your tools need, and no more.

Public apps that use sensitive scopes need Google's verification.

## Pattern B: one shared platform token

Some platforms give your company one API token, or you authorise one account once. The token sits in
`.env` on the server. Users still sign in (with Google, say) only to prove who they are.

**Everyone you allow sees everything that token sees.** Say that out loud before you invite people,
and use a token from a user with the narrowest access that works.

If the token expires, refresh it in code: on HTTP 401, use the refresh token once and retry. Note in
your calendar when the refresh token itself expires.

## Always: an allow-list

Signing in only proves identity. Anyone has a Google account. Check the email on **every tool call**:

```python
claims.get("email_verified") and (email in ALLOWED_EMAILS
                                  or email.rsplit("@", 1)[-1] in ALLOWED_DOMAINS)
```

Refuse to start in hosted mode if both lists are empty.
