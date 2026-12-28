from __future__ import annotations

import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from urllib.error import HTTPError, URLError

SCRIPT = Path(__file__).resolve().parents[1] / "tools" / "local_sync.py"
SPEC = importlib.util.spec_from_file_location("local_sync", SCRIPT)
local_sync = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(local_sync)


class LocalSyncTests(unittest.TestCase):
    def test_big_integers_are_preserved_as_decimal_strings(self):
        value = {"gold": 10**18, "wave": 2**53, "normal": 42, "nested": [True, -10**20]}
        safe = local_sync.json_safe(value)
        self.assertEqual(safe["gold"], "1000000000000000000")
        self.assertEqual(safe["wave"], "9007199254740992")
        self.assertEqual(safe["normal"], 42)
        self.assertEqual(safe["nested"], [True, "-100000000000000000000"])

    def test_payload_is_versioned_and_marks_unknown_game_version(self):
        payload = local_sync.make_payload({"wave": 30, "gold": 10**16})
        self.assertEqual(payload["schemaVersion"], 1)
        self.assertEqual(payload["source"], "local-save-read-only")
        self.assertIsNone(payload["gameVersion"])
        self.assertEqual(payload["data"]["gold"], "10000000000000000")
        self.assertTrue(payload["extractedAt"].endswith("Z"))

    def test_site_url_requires_tls_outside_loopback(self):
        self.assertEqual(
            local_sync.validate_site_url("https://gc.example/"),
            "https://gc.example/api/companion-import",
        )
        self.assertEqual(
            local_sync.validate_site_url("http://127.0.0.1:8790"),
            "http://127.0.0.1:8790/api/companion-import",
        )
        for url in (
            "http://gc.example",
            "https://user:pass@gc.example",
            "https://gc.example/path",
            "file:///tmp/site",
        ):
            with self.subTest(url=url), self.assertRaises(local_sync.SyncError):
                local_sync.validate_site_url(url)

    def test_adb_arguments_reject_untrusted_paths_and_serials(self):
        base = [
            "--site", "https://gc.example",
            "--parser", "/private/readsave.py",
            "--account-dir", "/private/account",
            "--tables-dir", "/private/tables",
        ]
        for extra in (
            ["--serial", "serial;touch-/tmp/pwned", "--remote-file", "/data/save"],
            ["--serial", "device", "--remote-file", "/data/../secret"],
            ["--serial", "device", "--remote-file", "relative/path"],
            ["--serial", "device", "--remote-file", "/data/file;echo-bad"],
        ):
            with self.subTest(extra=extra), self.assertRaises(SystemExit):
                local_sync.parse_args(base + extra)

        parsed = local_sync.parse_args(base + [
            "--serial", "emulator-5554",
            "--remote-file", "/data/data/com.example.game/files/data.dat",
        ])
        self.assertEqual(parsed.serial, "emulator-5554")

    def test_non_finite_numbers_are_rejected(self):
        for value in (float("nan"), float("inf"), float("-inf")):
            with self.subTest(value=value), self.assertRaises(local_sync.SyncError):
                local_sync.json_safe({"unsafe": value})

    def test_save_file_is_read_without_modification(self):
        with tempfile.TemporaryDirectory() as folder:
            save = Path(folder) / "data.dat"
            save.write_bytes(b"synthetic-save")
            before = save.read_bytes()
            args = type("Args", (), {"save_file": save, "serial": None})()
            self.assertEqual(local_sync.read_source(args), before)
            self.assertEqual(save.read_bytes(), before)

    def test_empty_and_oversized_saves_are_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            save = Path(folder) / "empty.dat"
            save.write_bytes(b"")
            args = type("Args", (), {"save_file": save, "serial": None})()
            with self.assertRaises(local_sync.SyncError):
                local_sync.read_source(args)
            save.write_bytes(b"x" * (local_sync.MAX_SAVE_BYTES + 1))
            with self.assertRaises(local_sync.SyncError):
                local_sync.read_source(args)

    def test_parser_runs_with_temporary_input_and_returns_json(self):
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            parser = base / "fake_reader.py"
            parser.write_text(
                "import json, sys\n"
                "assert open(sys.argv[1], 'rb').read() == b'test-save'\n"
                "print(json.dumps({'wave': 25, 'units': {'Archer': 120}}))\n",
                encoding="utf-8",
            )
            account = base / "account"
            tables = base / "tables"
            account.mkdir()
            tables.mkdir()
            temp_save = local_sync.write_private_temp(b"test-save")
            try:
                args = type(
                    "Args", (), {"parser": parser, "account_dir": account, "tables_dir": tables}
                )()
                result = local_sync.parse_save(temp_save, args)
            finally:
                temp_save.unlink(missing_ok=True)
            self.assertEqual(result, {"wave": 25, "units": {"Archer": 120}})

    def test_parser_rejects_bad_json_and_nonzero_exit(self):
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder)
            account = base / "account"
            tables = base / "tables"
            account.mkdir()
            tables.mkdir()
            temp_save = local_sync.write_private_temp(b"x")
            args = type("Args", (), {"account_dir": account, "tables_dir": tables})()
            try:
                args.parser = base / "bad_json.py"
                args.parser.write_text("print('not json')\n", encoding="utf-8")
                with self.assertRaises(local_sync.SyncError):
                    local_sync.parse_save(temp_save, args)
                args.parser.write_text("raise SystemExit(4)\n", encoding="utf-8")
                with self.assertRaises(local_sync.SyncError):
                    local_sync.parse_save(temp_save, args)
            finally:
                temp_save.unlink(missing_ok=True)

    def test_temp_file_is_private(self):
        path = local_sync.write_private_temp(b"secret bytes")
        try:
            self.assertEqual(path.read_bytes(), b"secret bytes")
            self.assertEqual(path.stat().st_mode & 0o777, 0o600)
        finally:
            path.unlink(missing_ok=True)

    def test_upload_uses_bearer_token_and_confirms_success(self):
        class Response:
            def __enter__(self):
                return self
            def __exit__(self, *args):
                return False
            def read(self, _max):
                return b'{"ok":true,"syncRevision":2,"status":"partial"}'

        payload = local_sync.make_payload({"wave": 2})
        with mock.patch.object(local_sync.urllib.request, "build_opener") as build_opener:
            build_opener.return_value.open.return_value = Response()
            result = local_sync.upload_profile(
                "https://gc.example/api/companion-import", payload, "a" * 48, 10
            )
        request = build_opener.return_value.open.call_args.args[0]
        self.assertIsInstance(build_opener.call_args.args[0], local_sync.NoRedirectHandler)
        self.assertEqual(request.get_header("Authorization"), "Bearer " + "a" * 48)
        self.assertEqual(request.get_method(), "POST")
        self.assertEqual(result["syncRevision"], 2)

    def test_upload_network_failure_is_not_reported_as_success(self):
        with mock.patch.object(local_sync.urllib.request, "build_opener") as build_opener:
            build_opener.return_value.open.side_effect = URLError("offline")
            with self.assertRaisesRegex(local_sync.SyncError, "Impossible de joindre"):
                local_sync.upload_profile(
                    "https://gc.example/api/companion-import",
                    local_sync.make_payload({}), "b" * 48, 1
                )

    def test_upload_does_not_follow_redirects(self):
        redirect = HTTPError(
            "https://gc.example/api/companion-import",
            302, "redirect", {}, None,
        )
        with mock.patch.object(local_sync.urllib.request, "build_opener") as build_opener:
            build_opener.return_value.open.side_effect = redirect
            with self.assertRaisesRegex(local_sync.SyncError, "erreur pendant l'import"):
                local_sync.upload_profile(
                    "https://gc.example/api/companion-import",
                    local_sync.make_payload({}), "d" * 48, 1
                )
        self.assertIsInstance(build_opener.call_args.args[0], local_sync.NoRedirectHandler)

    def test_upload_requires_a_valid_token_and_site_confirmation(self):
        with self.assertRaises(local_sync.SyncError):
            local_sync.upload_profile(
                "https://gc.example/api/companion-import",
                local_sync.make_payload({}), "short", 1
            )

        class Response:
            def __enter__(self):
                return self
            def __exit__(self, *args):
                return False
            def read(self, _max):
                return b'{"ok":false}'

        with mock.patch.object(local_sync.urllib.request, "build_opener") as build_opener:
            build_opener.return_value.open.return_value = Response()
            with self.assertRaises(local_sync.SyncError):
                local_sync.upload_profile(
                    "https://gc.example/api/companion-import",
                    local_sync.make_payload({}), "c" * 48, 1
                )


if __name__ == "__main__":
    unittest.main()
