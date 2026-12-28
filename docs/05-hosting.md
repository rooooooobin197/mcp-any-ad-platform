# Hosting it for a team

Any small Linux server with a domain name works. Files: [deploy/](../deploy).

```bash
sudo useradd --system mymcp
sudo mkdir -p /opt/my-mcp
sudo cp server.py requirements.txt /opt/my-mcp/
sudo cp .env /opt/my-mcp/.env                 # MCP_MODE=hosted, BASE_URL, Google client, allow-list
sudo sed -i 's/\r$//' /opt/my-mcp/.env        # needed if the file came from Windows
sudo chown root:mymcp /opt/my-mcp/.env && sudo chmod 640 /opt/my-mcp/.env
sudo python3 -m venv /opt/my-mcp/.venv
sudo /opt/my-mcp/.venv/bin/pip install -r /opt/my-mcp/requirements.txt
sudo cp mcp.service /etc/systemd/system/my-mcp.service
sudo systemctl enable --now my-mcp
curl http://127.0.0.1:8000/health             # ok

sudo cp nginx.conf /etc/nginx/sites-available/my-mcp
sudo ln -s /etc/nginx/sites-available/my-mcp /etc/nginx/sites-enabled/
sudo nginx -t && sudo systemctl reload nginx
sudo certbot --nginx -d mcp.example.com
```

Your server URL is `https://mcp.example.com/mcp`.

## Many servers on one domain

Run each on its own port and publish it under a path, `https://example.com/<name>/mcp`. Each needs its
own `BASE_URL` (`https://example.com/<name>`), its own redirect URI, and nginx routes for the path
and for the OAuth discovery documents under `/.well-known/`. Test sign-in for each one.

## Keep in mind

- Changing `JWT_SIGNING_KEY` signs everyone out.
- Restart the service after changing code or `.env`.
- Before you overwrite a file on the server, compare it with your copy: hot fixes get lost this way.
