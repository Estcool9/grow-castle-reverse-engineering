# Public website and deployment overview

Canonical URL: **https://growcastle.est1.dev/**

This is the public companion/advice website associated with the Grow Castle Reverse Engineering project. It is unofficial and is not affiliated with or endorsed by RAON GAMES.

## Hosting model

The application is hosted on the project maintainer's self-managed Proxmox homelab, rather than GitHub Pages or a managed static hosting provider.

At a high level, requests pass through:

```text
Browser
  -> Cloudflare-managed DNS for est1.dev
  -> maintainer-operated network / public ingress
  -> Nginx Proxy Manager (OpenResty)
  -> private web application service on a Proxmox LXC
```

The DNS configuration uses a wildcard subdomain record, so `growcastle.est1.dev` is resolved through the `*.est1.dev` route to the zone apex. Nginx Proxy Manager terminates HTTPS using a Let's Encrypt wildcard certificate and forwards traffic to the private application service over HTTP inside the homelab.

The application process is managed by systemd on the application guest. The backend port is not intended to be exposed directly; the host firewall allows the reverse proxy to reach it.

Private hostnames, IP addresses, guest IDs, internal ports, filesystem paths, firewall details, certificate paths and private account data are intentionally omitted from this public document. They are maintained in the private homelab documentation.

## Access and security

- The site is reachable at the canonical HTTPS URL.
- The application has its own site-password authentication. This is not a Grow Castle login and must not be reused as a game password.
- HTTPS is forced at the reverse proxy; HSTS and HTTP/2 are enabled.
- The reverse proxy has exploit-blocking rules and sends a `noindex` directive. **Noindex is not an access-control mechanism.**
- The public hostname is Internet-facing; the app's authentication is therefore security-sensitive. Keep the site password private and do not place secrets, save files or account exports in public GitHub artifacts.
- The live runtime and private save parser are deployed separately from this public repository. No GitHub Actions auto-deployment path was identified during this review; do not assume that merging a repository change updates the live website.

## Validation snapshot — 2026-12-28

The following read-only checks were completed:

| Check | Result |
|---|---|
| Public DNS lookup for `growcastle.est1.dev` | Resolves through the configured wildcard DNS chain |
| HTTPS GET `/` | HTTP 200 |
| HTTPS GET `/api/me` | HTTP 200 (endpoint responds; this is not evidence that a login succeeded) |
| HTTPS HEAD `/` | HTTP 404; use GET for availability checks until HEAD handling is investigated |
| Application service on its Proxmox guest | Active/running |
| Reverse proxy service | Active/running |
| Generated proxy-host configuration | Confirms the expected application upstream |
| Backend firewall | Allows the reverse proxy to reach the application port |

A prior project handover records an end-to-end public-access test after the site was changed from LAN-only to public access. The current CLI probe was run from the project homelab environment and may traverse its WAN/hairpin path; it is not an independent off-site mobile-network test.

## Current application capabilities and limitations

The site provides player advice and profile views. The observed import methods include manual data entry, screenshot reading, local save-file import and nickname-based season-wave lookup. The public season endpoint is not a complete player-profile API.

A screenshot-free full-account workflow remains dependent on a supported official Grow Castle installation and an authorized local read-only bridge to the app's local save. The site must not request the game's password or email PIN, imitate the official client, bypass Play Integrity, or write to the game's cloud.

## Maintenance boundary

The public repository contains sanitized research, scripts and documentation. Production application code, private parsers, user profiles, credentials and homelab configuration stay outside the public repository. Changes to this repository do not deploy the site unless a separate deployment process is explicitly implemented and documented.

For the private operational runbook, use the maintainer's Obsidian note `AI/Projects/Grow-Castle-Website-Deployment.md`.
