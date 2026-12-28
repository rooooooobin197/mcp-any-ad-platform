"""
Starter MCP server for an ad platform (read-only).

Runs out of the box on built-in sample data, so you can connect it to your AI app before you have
any API access. Then replace the three "PLATFORM" sections with your platform's API.

  python server.py                  local (stdio), for yourself
  MCP_MODE=hosted python server.py  HTTPS behind nginx, Google sign-in, shared platform token
"""

import datetime
import functools
import json
import os
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import urlencode, urlparse

from dotenv import load_dotenv
from fastmcp import FastMCP

load_dotenv(Path(__file__).with_name(".env"), override=True)

HOSTED = os.getenv("MCP_MODE", "local").lower() == "hosted"
ALLOWED_DOMAINS = {d.strip().lower() for d in os.getenv("ALLOWED_DOMAINS", "").split(",") if d.strip()}
ALLOWED_EMAILS = {e.strip().lower() for e in os.getenv("ALLOWED_EMAILS", "").split(",") if e.strip()}

# ── PLATFORM 1 of 3: where the API lives and how to authenticate ────────────
API_BASE = os.getenv("API_BASE", "")  # e.g. https://api.example.com/v1/  (empty = sample data)
API_TOKEN = os.getenv("API_TOKEN", "")


def _auth_headers() -> dict:
    return {"Authorization": f"Bearer {API_TOKEN}"}


# ── Sign-in for the hosted server (same for every platform) ─────────────────
def _hosted_auth():
    from fastmcp.server.auth.providers.google import GoogleProvider
    missing = [k for k in ("GOOGLE_CLIENT_ID", "GOOGLE_CLIENT_SECRET", "BASE_URL", "JWT_SIGNING_KEY")
               if not os.getenv(k)]
    if not (ALLOWED_DOMAINS or ALLOWED_EMAILS):
        missing.append("ALLOWED_DOMAINS or ALLOWED_EMAILS")
    if missing:
        raise SystemExit(f"Hosted mode needs: {', '.join(missing)}")
    return GoogleProvider(
        client_id=os.environ["GOOGLE_CLIENT_ID"], client_secret=os.environ["GOOGLE_CLIENT_SECRET"],
        base_url=os.environ["BASE_URL"], jwt_signing_key=os.environ["JWT_SIGNING_KEY"],
        required_scopes=["openid", "https://www.googleapis.com/auth/userinfo.email"],
        extra_authorize_params={"prompt": "select_account"})


def is_allowed(email: str, verified) -> bool:
    email = (email or "").lower()
    return bool(email and verified) and (email in ALLOWED_EMAILS or email.rsplit("@", 1)[-1] in ALLOWED_DOMAINS)


def _check_user():
    """Anyone can sign in with Google; only allow-listed people get data."""
    if not HOSTED:
        return
    from fastmcp.server.dependencies import get_access_token
    tok = get_access_token()
    claims = tok.claims if tok else {}
    if not is_allowed(claims.get("email"), claims.get("email_verified")):
        raise PermissionError(f"{claims.get('email') or 'This account'} is not allowed to use this server.")


# ── HTTP ────────────────────────────────────────────────────────────────────
class PlatformError(Exception):
    pass


def _get(path: str, **params) -> dict:
    """The only way out to the platform, and it only sends GET: that is what makes this read-only."""
    url = API_BASE.rstrip("/") + "/" + path + ("?" + urlencode(params) if params else "")
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=_auth_headers()), timeout=45) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        raise PlatformError(f"{e.code}: {e.reason}") from None
    except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
        raise PlatformError(f"Could not reach the platform: {getattr(e, 'reason', e)}") from None


mcp = FastMCP("my-ad-platform", auth=_hosted_auth() if HOSTED else None, instructions=(
    "Ad platform reporting, read-only. Start with list_accounts, then list_campaigns, then "
    "get_performance. Dates are YYYY-MM-DD, end date included. Always state the currency."))


def tool(fn):
    """Register a tool: check the caller, and return errors as {'error': ...} the model can act on."""
    @functools.wraps(fn)
    def wrapped(*args, **kwargs):
        _check_user()
        try:
            return fn(*args, **kwargs)
        except (PlatformError, ValueError) as e:
            return {"error": str(e)}
    mcp.tool()(wrapped)
    return wrapped


# ── Helpers ─────────────────────────────────────────────────────────────────
def numeric_id(value: str) -> str:
    """IDs go into URLs, so reject anything that is not a plain number."""
    value = str(value).strip()
    if not (value.isascii() and value.isdigit()):
        raise ValueError(f"Not a numeric ID: {value!r}")
    return value


def date_range(start_date: str, end_date: str) -> tuple[str, str]:
    try:
        start, end = datetime.date.fromisoformat(start_date), datetime.date.fromisoformat(end_date)
    except ValueError:
        raise ValueError("Dates must be YYYY-MM-DD.") from None
    if not 0 <= (end - start).days <= 366:
        raise ValueError("end_date must be on or after start_date, at most 366 days later.")
    return str(start), str(end)


def with_rates(row: dict) -> dict:
    """Compute rates here, not in the model. Never average rates: recompute them from totals."""
    imps, clicks, spend, conv = (row.get(k) or 0 for k in ("impressions", "clicks", "spend", "conversions"))
    return {**row,
            "ctr_pct": round(100 * clicks / imps, 3) if imps else None,
            "cpm": round(1000 * spend / imps, 2) if imps else None,
            "cpc": round(spend / clicks, 2) if clicks else None,
            "cpa": round(spend / conv, 2) if conv else None}


# ── PLATFORM 2 of 3: sample data, delete once API_BASE is set ───────────────
SAMPLE = {
    "accounts": [{"id": "1001", "name": "Sample account", "currency": "USD"}],
    "campaigns": [{"id": "2001", "name": "Sample campaign", "status": "ACTIVE"}],
    "performance": [{"campaign_id": "2001", "impressions": 10000, "clicks": 120,
                     "spend": 85.5, "conversions": 6}],
}


# ── PLATFORM 3 of 3: tools. Change paths and field names to match your API. ──
@tool
def list_accounts() -> dict:
    """Ad accounts this server can read. Call this first."""
    return {"accounts": _get("accounts")["data"] if API_BASE else SAMPLE["accounts"],
            "sample_data": not API_BASE}


@tool
def list_campaigns(account_id: str) -> dict:
    """Campaigns of one account: id, name, status."""
    account_id = numeric_id(account_id)
    rows = _get(f"accounts/{account_id}/campaigns")["data"] if API_BASE else SAMPLE["campaigns"]
    return {"campaigns": rows, "sample_data": not API_BASE}


@tool
def get_performance(account_id: str, start_date: str, end_date: str) -> dict:
    """Spend, impressions, clicks, conversions, CTR, CPM, CPC, CPA per campaign.
    Dates YYYY-MM-DD, end_date included."""
    account_id = numeric_id(account_id)
    start, end = date_range(start_date, end_date)
    rows = (_get(f"accounts/{account_id}/performance", start=start, end=end)["data"]
            if API_BASE else SAMPLE["performance"])
    return {"rows": [with_rates(r) for r in rows], "from": start, "to": end, "sample_data": not API_BASE}


@mcp.custom_route("/health", methods=["GET"])
async def health(_request):
    from starlette.responses import PlainTextResponse
    return PlainTextResponse("ok")


if __name__ == "__main__":
    if HOSTED:
        mcp.run(transport="http", host=os.getenv("HOST", "127.0.0.1"), port=int(os.getenv("PORT", "8000")),
                allowed_hosts=[urlparse(os.environ["BASE_URL"]).hostname, "localhost", "127.0.0.1"])
    else:
        mcp.run()  # stdio
