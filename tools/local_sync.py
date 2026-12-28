#!/usr/bin/env python3
"""Read a local Grow Castle save and upload a sanitized profile to the website.

The companion never authenticates to Grow Castle, never handles email/PINs,
and only reads the save supplied by the owner (file or explicitly authorized
ADB exec-out cat access). It does not write to the device.
"""
from __future__ import annotations

import argparse
import getpass
import json
import math
import os
import re
import subprocess
import sys
import tempfile
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

MAX_SAVE_BYTES = 20 * 1024 * 1024
MAX_PROFILE_BYTES = 2 * 1024 * 1024
JS_MAX_SAFE_INTEGER = 9_007_199_254_740_991


class SyncError(Exception):
    """Expected, user-safe synchronization error."""


class NoRedirectHandler(urllib.request.HTTPRedirectHandler):
    """Do not forward the short-lived bearer token to a redirect target."""

    def redirect_request(self, req, fp, code, msg, headers, new_url):
        return None


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--save-file", type=Path, help="existing local save file (read-only)")
    source.add_argument("--serial", help="authorized ADB device serial; reads with exec-out cat only")
    parser.add_argument("--remote-file", help="absolute save path on device; required with --serial")
    parser.add_argument("--site", required=True, help="site origin, for example https://example.invalid")
    parser.add_argument("--parser", type=Path, required=True, help="private readsave.py parser path (kept local)")
    parser.add_argument("--account-dir", type=Path, required=True, help="private parser support directory (kept local)")
    parser.add_argument("--tables-dir", type=Path, required=True, help="local extracted text tables")
    parser.add_argument("--game-version", help="optional version verified by the owner; omitted when unknown")
    parser.add_argument("--timeout", type=int, default=30, help="network timeout in seconds (default: 30)")
    args = parser.parse_args(argv)
    if args.serial and not args.remote_file:
        parser.error("--remote-file is required with --serial")
    if args.save_file and args.remote_file:
        parser.error("--remote-file can only be used with --serial")
    if args.timeout < 1 or args.timeout > 180:
        parser.error("--timeout must be between 1 and 180 seconds")
    if args.serial and not re.fullmatch(r"[A-Za-z0-9._:-]{1,128}", args.serial):
        parser.error("--serial contains unsupported characters")
    if args.remote_file:
        remote = Path(args.remote_file)
        if not remote.is_absolute() or ".." in remote.parts or not re.fullmatch(r"/[A-Za-z0-9._/-]+", args.remote_file):
            parser.error("--remote-file must be an absolute path without parent traversal or special characters")
    return args


def validate_site_url(site: str) -> str:
    try:
        parsed = urllib.parse.urlsplit(site)
        _ = parsed.port
    except ValueError as exc:
        raise SyncError("URL du site invalide.") from exc
    if parsed.scheme not in {"https", "http"} or not parsed.hostname:
        raise SyncError("URL du site invalide : HTTPS est requis sauf pour une adresse locale.")
    local_hosts = {"localhost", "127.0.0.1", "::1"}
    if parsed.scheme != "https" and parsed.hostname not in local_hosts:
        raise SyncError("HTTP non chiffré est autorisé uniquement sur localhost.")
    if parsed.username or parsed.password or parsed.query or parsed.fragment:
        raise SyncError("L'URL du site ne doit contenir ni identifiants, ni paramètres, ni fragment.")
    if parsed.path not in {"", "/"}:
        raise SyncError("Indique uniquement l'origine du site, sans chemin.")
    return urllib.parse.urlunsplit((parsed.scheme, parsed.netloc, "", "", "")).rstrip("/") + "/api/companion-import"


def read_source(args: argparse.Namespace) -> bytes:
    if args.save_file:
        try:
            data = args.save_file.read_bytes()
        except OSError as exc:
            raise SyncError("Impossible de lire le fichier de sauvegarde local.") from exc
    else:
        command = ["adb", "-s", args.serial, "exec-out", "cat", args.remote_file]
        try:
            result = subprocess.run(
                command, check=False, stdout=subprocess.PIPE,
                stderr=subprocess.PIPE, timeout=60,
            )
        except FileNotFoundError as exc:
            raise SyncError("ADB n'est pas installé sur cet ordinateur.") from exc
        except subprocess.TimeoutExpired as exc:
            raise SyncError("La lecture ADB a dépassé le délai autorisé.") from exc
        if result.returncode:
            detail = result.stderr.decode("utf-8", "replace").strip()
            message = "La lecture ADB en lecture seule a échoué."
            if detail:
                message += " Vérifie le câble, l'autorisation ADB et les droits de lecture déjà accordés."
            raise SyncError(message)
        data = result.stdout
    if not data:
        raise SyncError("Le fichier de sauvegarde est vide.")
    if len(data) > MAX_SAVE_BYTES:
        raise SyncError("Le fichier de sauvegarde dépasse la limite de 20 Mio.")
    return data


def write_private_temp(data: bytes) -> Path:
    fd, filename = tempfile.mkstemp(prefix="growcastle-save-", suffix=".dat")
    path = Path(filename)
    try:
        os.fchmod(fd, 0o600)
        with os.fdopen(fd, "wb") as stream:
            stream.write(data)
    except Exception:
        try:
            os.close(fd)
        except OSError:
            pass
        path.unlink(missing_ok=True)
        raise
    return path


def parse_save(path: Path, args: argparse.Namespace) -> dict[str, Any]:
    for required in (args.parser, args.account_dir, args.tables_dir):
        if not required.exists():
            raise SyncError("Le lecteur local ou l'un de ses répertoires de données est introuvable.")
    command = [
        sys.executable, "-B", str(args.parser), str(path),
        str(args.account_dir), str(args.tables_dir),
    ]
    try:
        result = subprocess.run(
            command, check=False, stdout=subprocess.PIPE,
            stderr=subprocess.PIPE, timeout=60,
        )
    except subprocess.TimeoutExpired as exc:
        raise SyncError("Le lecteur local a dépassé le délai autorisé.") from exc
    except OSError as exc:
        raise SyncError("Impossible de démarrer le lecteur local.") from exc
    if result.returncode:
        raise SyncError("Le lecteur local a refusé la sauvegarde ; aucune donnée n'a été importée.")
    try:
        profile = json.loads(result.stdout)
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise SyncError("Le lecteur local n'a pas renvoyé un JSON valide.") from exc
    if not isinstance(profile, dict):
        raise SyncError("Le lecteur local n'a pas renvoyé un objet de profil.")
    return profile


def json_safe(value: Any) -> Any:
    """Preserve integers which JavaScript Number cannot represent exactly."""
    if value is None or isinstance(value, (str, bool)):
        return value
    if isinstance(value, float):
        if not math.isfinite(value):
            raise SyncError("Le lecteur a produit un nombre non fini.")
        return value
    if isinstance(value, int):
        return value if -JS_MAX_SAFE_INTEGER <= value <= JS_MAX_SAFE_INTEGER else str(value)
    if isinstance(value, list):
        return [json_safe(item) for item in value]
    if isinstance(value, dict):
        return {str(key): json_safe(item) for key, item in value.items()}
    raise SyncError("Le lecteur a produit un type de donnée non pris en charge.")


def make_payload(data: dict[str, Any], game_version: str | None = None) -> dict[str, Any]:
    if game_version is not None and (not game_version.strip() or len(game_version) > 40):
        raise SyncError("La version du jeu indiquée est invalide.")
    return {
        "schemaVersion": 1,
        "source": "local-save-read-only",
        "gameVersion": game_version,
        "extractedAt": datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z"),
        "data": json_safe(data),
    }


def upload_profile(endpoint: str, payload: dict[str, Any], token: str, timeout: int) -> dict[str, Any]:
    if not token or len(token) < 40 or len(token) > 100 or any(c.isspace() for c in token):
        raise SyncError("Jeton de synchronisation invalide.")
    encoded = json.dumps(payload, ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode("utf-8")
    if len(encoded) > MAX_PROFILE_BYTES:
        raise SyncError("Le profil nettoyé dépasse la limite de 2 Mio.")
    request = urllib.request.Request(
        endpoint, data=encoded, method="POST",
        headers={
            "Authorization": "Bearer " + token,
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
    )
    try:
        opener = urllib.request.build_opener(NoRedirectHandler())
        with opener.open(request, timeout=timeout) as response:
            result = json.loads(response.read(MAX_PROFILE_BYTES + 1))
    except urllib.error.HTTPError as exc:
        if exc.code in {400, 401, 403, 413, 422}:
            raise SyncError("Le site a refusé cet import : vérifie le jeton, son expiration et le format du profil.") from exc
        raise SyncError("Le site a renvoyé une erreur pendant l'import.") from exc
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        raise SyncError("Impossible de joindre le site ; aucune confirmation d'import n'a été reçue.") from exc
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise SyncError("Le site a renvoyé une réponse invalide.") from exc
    if not isinstance(result, dict) or result.get("ok") is not True:
        raise SyncError("Le site n'a pas confirmé la réussite de l'import.")
    return result


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    try:
        endpoint = validate_site_url(args.site)
        token = getpass.getpass("Jeton temporaire généré sur le site (non affiché) : ").strip()
        if not token:
            raise SyncError("Aucun jeton fourni.")
        raw = read_source(args)
        temp_path = write_private_temp(raw)
        try:
            data = parse_save(temp_path, args)
        finally:
            temp_path.unlink(missing_ok=True)
        payload = make_payload(data, args.game_version)
        result = upload_profile(endpoint, payload, token, args.timeout)
        print(
            "Import confirmé : révision {revision} ({status}).".format(
                revision=result.get("syncRevision", "?"),
                status="complet" if result.get("status") == "success" else "partiel",
            )
        )
        return 0
    except SyncError as exc:
        print("Erreur : " + str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
