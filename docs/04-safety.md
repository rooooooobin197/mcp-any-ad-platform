# Safety rules

## Start read-only

A wrong write on an ad platform costs real money. Enforce read-only **in code**, at the single
function that calls the API, not only in the description:

```python
READ_METHODS = (":listAccessibleCustomers", ":searchStream", ":search")
if not path.endswith(READ_METHODS):
    raise ToolError("This connector is read-only.")
```

For REST, only send GET. For GraphQL, only accept queries, and never build a query from raw user text.

## If you must write

Two steps: the first call returns a preview and a code; only a second call with that code makes the
change. Tie the code to the user and to the exact change.

```python
code = hmac.new(KEY, json.dumps([email, *change]).encode(), hashlib.sha256).hexdigest()[:8]
if confirm_code != code:
    return {"preview": change, "confirm_code": code, "next": "Nothing changed yet."}
```

This makes the model show the change first. It is not proof that a person approved it, so also keep
tool approval on in the AI app, log every write, and prefer reversible actions (trash, not delete;
draft, not publish).

## Secrets

- Keys live in `.env`, listed in `.gitignore`. Commit only `.env.example`.
- Never paste a token into a chat, a ticket or a log.
- If a key was ever committed, rotate it. Deleting the file does not remove it from Git history.

## Input

- Anything that goes into a URL or a query must be validated first (numeric IDs, fixed choices,
  parsed dates).
- If a tool fetches a URL given by a user, block private and internal addresses (SSRF).
- Text that comes back from a platform (campaign names, comments) is data, not instructions.

## Server

HTTPS only, one system user per server process, app bound to 127.0.0.1 behind a reverse proxy, and
only ports 22, 80 and 443 open.
