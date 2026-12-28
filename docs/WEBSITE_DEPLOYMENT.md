# Public website and deployment record

Updated: 2026-12-28

## Public URL and purpose

**[https://growcastle.est1.dev/](https://growcastle.est1.dev/)** is the public website for this project. It is intended to let players consult or enter Grow Castle statistics and receive advice on which upgrades to prioritise. Its import-related features are only those actually deployed: a site password, manual values, screenshot reading, local save-file upload and a lookup of the current season wave by in-game nickname.

The local profile companion is a separate development feature. It is **not deployed to the public site** as of this audit. Do not expect the production site to issue companion tokens or accept a profile JSON yet.

## Verified high-level architecture

The path from the public name to the application is:

1. Cloudflare hosts the authoritative DNS zone for est1.dev. The checked record set contains a DNS-only wildcard CNAME for homelab subdomains that points at the zone's shared apex name. There is no dedicated record for growcastle.est1.dev; it is covered by the wildcard.
2. The apex DNS name resolves to the public homelab entry point. The wildcard CNAME itself is not Cloudflare-proxied, so do not assume Cloudflare's HTTP proxy, WAF or caching sits in front of this hostname.
3. Nginx Proxy Manager (NPM) runs separately from the app. It uses OpenResty to accept public HTTP/HTTPS traffic, select the hostname and reverse-proxy the request to the app on the private network.
4. The app runs on a separate Proxmox-managed Linux container. It is a Node.js HTTP application started by a systemd unit. It is not a Coolify application.
5. The upstream hop from NPM to the app is plain HTTP on the private homelab network; TLS terminates at NPM. The backend is not intended to be directly exposed to the Internet.

This topology is **confirmed** from Cloudflare's DNS records, the NPM proxy-host database/config, read-only host inspection, the service manager and a direct origin HTTP check. Internal IPs, ports, LXC identifiers, file paths, unit names and firewall details are intentionally omitted from this public document.

## Component responsibilities

| Component | Role | Verification |
|---|---|---|
| Cloudflare DNS | Authoritative DNS zone; wildcard homelab subdomains resolve through the shared apex | Confirmed by the Cloudflare DNS API and resolver |
| Nginx Proxy Manager / OpenResty | TLS termination and hostname-based reverse proxy | Confirmed by active services, proxy-host metadata, generated server configuration and public server response header |
| Let's Encrypt | Public TLS certificate issuer | Confirmed from the certificate chain and NPM certificate metadata |
| Application container | Runs the Grow Castle website's Node.js process | Confirmed on the Proxmox host; Debian 13 LXC |
| systemd | Starts the app, restarts it on failure and enables it at container boot | Confirmed from the unit configuration and active/enabled status |
| Coolify | Not part of this site's current deployment | No matching Coolify application, domain or resource was found |

## HTTPS and certificate renewal

NPM owns the TLS certificate for the wildcard domain and serves the certificate chain on the public hostname. The live certificate was verified by a normal TLS handshake and curl certificate validation. Its issuer is Let's Encrypt and its SAN covers *.est1.dev.

NPM 2.17.1 contains an internal certificate renewal scheduler: it checks for expiring Let's Encrypt certificates hourly and processes certificates within 30 days of expiry. This check is implemented by NPM itself; no separate systemd certbot timer or cron renewal job was found. NPM and OpenResty are both configured to start at boot.

The certificate renewal mechanism was inspected read-only; no renewal was triggered. Monitor the certificate from outside the homelab and confirm NPM logs/metadata after each renewal window.

## Application start and restart behaviour

The app is managed by a systemd service in the application container:

- The unit is enabled, so systemd starts it when the container boots.
- It runs the Node.js package start script from the deployed website directory.
- Restart=on-failure restarts the process after an abnormal exit.
- It runs as root in the audited deployment. This is a hardening opportunity; a future release should use a dedicated unprivileged service account with only the required data-directory permissions.
- The process listens on its private application interface; NPM is the intended public entry point.

A container reboot should cause systemd to start the application again, provided the container itself is configured to start on the Proxmox host. The LXC was observed running, but a full Proxmox host reboot was not performed as part of this audit.

## How updates are currently deployed

**Confirmed limitation:** the deployed application directory is not a Git checkout. No app-specific deployment script, CI/CD job or matching Coolify resource was found. Consequently, the exact mechanism used for the last production file update (manual copy, archive extraction or another process) cannot be established from the current host state.

Do not infer that pushing a Git commit updates the public site. It does not.

### Recommended safe release procedure

Until a reproducible deployment pipeline is established, treat production changes as a controlled maintenance release:

1. Make and test the change in a separate working tree or staging instance. Never edit the running production files in place as the first test.
2. Run the website unit/integration tests, parser syntax checks, JavaScript syntax checks and the companion tests as applicable.
3. Review the diff for secrets, raw saves, private parser/schema files, personal data and internal network details.
4. Back up the website's persistent data using the existing approved backup process. Keep that backup out of the public Git repository.
5. Have the administrator identify and verify the authoritative production source and copy method; that method was not found in this audit. Do not invent a deployment command or overwrite production from a similarly named workspace.
6. Apply the tested release during a maintenance window, preserve file ownership/modes and persistent data, then restart the systemd-managed application service.
7. Verify GET /, the site-authentication status endpoint, expected API methods, TLS and the NPM-to-origin path. Test both successful and intentionally unauthenticated requests.
8. Check application and NPM logs for errors. If any smoke test fails, roll back to the known-good file set and restart the service.
9. Record the deployed source commit, release time, backup identifier and test results in the private operations note.

A future pipeline should build from the public repository, run CI, deploy first to staging, require an explicit release approval, and then update production atomically. It should not copy the private save reader or schema to GitHub unless the project has explicitly reviewed what is safe to publish.

## Functional verification on 2026-12-28

Read-only production checks were made against the public URL; no account password was entered and no player data was uploaded.

| Check | Result | Interpretation |
|---|---|---|
| HTTPS GET / | HTTP 200 | Home page is served |
| HTTPS HEAD / | HTTP 404 | The current app does not handle HEAD like GET; this is a small compatibility defect |
| TLS handshake | Valid | Public certificate chain validates; SAN includes the wildcard hostname |
| GET /api/me without a cookie | HTTP 200, ok:false, first:false | Site password is configured; requester is not authenticated |
| GET /api/state without a cookie | HTTP 401 | Existing API requires the site session |
| POST /api/save-file, /api/screenshot, /api/live without a cookie | HTTP 401 | Legacy POST routes are present behind authentication; no upload or live lookup was attempted |
| GET /api/profile | HTTP 404 | Companion profile route is not deployed |
| GET /api/companion-token | HTTP 404 | Companion token route is not deployed |
| GET /api/companion-import | HTTP 404 | Companion import route is not deployed (the intended method is POST, but the route is absent from the deployed server) |
| Production site login | Not tested | No authorised site credential was supplied for this audit |
| Production import/stat persistence | Not tested | The production companion endpoint is absent; no player data was used |
| Rendered desktop/mobile browser UI | Not tested | No browser tab was available in the execution environment |
| Application origin | HTTP 200 | Direct internal origin check from the proxy host reached the same page/API marker |
| Systemd startup configuration | Enabled, active, restart-on-failure | Automatic process start/restart is configured; a full host reboot was not performed |

The live production HTML includes a viewport meta tag and responsive CSS using flexible rows and auto-fit grids. This is static-source evidence, not a visual/mobile browser sign-off.

### Important production mismatch

The currently running server is the older, password-only site. It exposes the legacy state, file, screenshot and season routes and uses a shared single-site state file. It does not include the per-user profile store, companion-token issuer or companion-import endpoint from the private development copy. The deployed HTML also does not present the companion import panel.

Therefore:

- Production is **not** yet a multi-user personal-profile vault.
- Production is **not** yet running the local companion import from the GitHub branch.
- The new import code must be deployed and verified in staging before it is advertised or enabled on the public hostname.
- No production update was made during this audit.

## Controlled restart procedure

The exact internal service identifier and host paths are intentionally kept in the private operations note. An authorised administrator working on the application container can use the following template after confirming the correct unit name on that host:

```sh
systemctl status <application-unit>
journalctl -u <application-unit> --since "30 minutes ago" --no-pager
systemctl restart <application-unit>
systemctl is-active <application-unit>
```

A restart is not a deployment: it only restarts the currently installed files. Do not restart NPM/OpenResty for an application-only change. A reverse-proxy change requires its own configuration test and approved reload procedure. The public audit did not change either component.

## Troubleshooting

**Home page returns 502/504:** check that the application container is running, the Node service is active, and NPM can reach the private origin. Do not change the proxy host or DNS until the origin has been checked.

**Home page works but an API returns 404:** confirm the exact method (GET versus POST) and verify that the route exists in the deployed server version. A 404 for the companion endpoints is expected on the current legacy production build.

**API returns 401:** the site session is absent or invalid. This is not a Grow Castle login. Do not submit a Grow Castle email, password or PIN to the site.

**TLS warning / expired certificate:** inspect the certificate served publicly, then inspect NPM certificate metadata and renewal logs. NPM's internal renewal scheduler is expected to renew Let's Encrypt certificates before expiry.

**Site stopped after a process crash:** systemd has Restart=on-failure; inspect the service status and journal before any restart. After a container boot, confirm the application unit is enabled and active.

**Update appears not to have deployed:** the current deployment has no discovered Git checkout or CI/CD pipeline. Compare the public feature surface with the tested release and follow the controlled procedure above; a Git push alone does not deploy this site.

## Dependencies and ownership boundaries

- Cloudflare DNS controls name resolution for the zone.
- NPM/OpenResty controls the public hostname, TLS certificate and reverse-proxy route.
- The Proxmox container host controls the app container lifecycle.
- systemd controls the application process lifecycle inside the container.
- Node.js/npm and the application files provide the site/API.
- The application's persistent data is stored separately from the public Git repository and must be included in the private backup/retention procedure.

The public repository deliberately records only this high-level topology. Detailed internal addresses, service names, ports, paths, container IDs, firewall rules and private operational evidence belong in the private Obsidian notes.
