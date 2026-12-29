# SPDX-License-Identifier: Apache-2.0
"""Conformance and live read-only invocation tests for operations/dockuri.json."""

from __future__ import annotations

import contextlib
import importlib.util
import inspect
import io
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = ROOT / "operations" / "dockuri.json"
SECRET_PATTERN = re.compile(
    r"(?:"
    + "gh"
    + r"p_|"
    + "github_"
    + r"pat_|"
    + "sk"
    + r"-[A-Za-z0-9_-]{12,}|"
    + "AK"
    + r"IA[0-9A-Z]{16}|"
    + "PRIV"
    + r"ATE KEY|"
    + r"bearer\s+[A-Za-z0-9._-]{16,})",
    re.IGNORECASE,
)


def _load_strict(path: Path) -> dict:
    def unique_object(pairs: list[tuple[str, object]]) -> dict:
        result: dict = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"duplicate JSON key: {key}")
            result[key] = value
        return result

    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_object)


def _load_module_from_path(rel_path: str):
    file_path = ROOT / rel_path
    mod_name = "pcb_dockuri_" + rel_path.replace("/", "_").removesuffix(".py")
    spec = importlib.util.spec_from_file_location(mod_name, file_path)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load module from {file_path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[mod_name] = module
    spec.loader.exec_module(module)
    return module


class PcbDockuriManifestTests(unittest.TestCase):
    def test_manifest_is_closed_read_only_and_secret_free(self) -> None:
        raw_text = MANIFEST_PATH.read_text(encoding="utf-8")
        self.assertIsNone(SECRET_PATTERN.search(raw_text))
        self.assertNotIn("/" + "home/", raw_text)

        manifest = _load_strict(MANIFEST_PATH)
        self.assertEqual(manifest["schema"], "wellmanifest.dockuri/manifest/v1")
        self.assertEqual(manifest["app"], "wellmanifest-pcb")
        self.assertEqual(manifest["repository"], "https://github.com/wellmanifest/pcb")
        self.assertEqual(manifest["authority"], "catalog_only_no_execution_grant")
        self.assertIs(manifest["grants_execution_authority"], False)

        ops = manifest["operations"]
        self.assertEqual(len(ops), 1)
        self.assertEqual(len({op["id"] for op in ops}), 1)
        self.assertEqual(len({op["uri"] for op in ops}), 1)

        op = ops[0]
        self.assertEqual(op["id"], "pcb_validate_standard")
        self.assertEqual(op["uri"], "proc://wellmanifest-pcb/standard/validate/v1")
        self.assertEqual(op["effects"], ["read"])
        self.assertEqual(op["runtimeRef"], "scripts/validate.py:main")
        self.assertEqual(op["inputSchema"]["type"], "object")
        self.assertIs(op["inputSchema"]["additionalProperties"], False)
        self.assertEqual(op["outputSchema"], {"type": "integer"})

    def test_runtime_ref_resolves_matches_signature_and_invokes(self) -> None:
        manifest = _load_strict(MANIFEST_PATH)
        op = manifest["operations"][0]
        rel_path, symbol = op["runtimeRef"].split(":", 1)
        self.assertTrue(rel_path.startswith("scripts/"), rel_path)
        module = _load_module_from_path(rel_path)
        target = getattr(module, symbol, None)
        self.assertTrue(callable(target), f"{op['runtimeRef']} is not callable")
        params = set(inspect.signature(target).parameters)
        self.assertTrue(set(op["inputSchema"]["required"]).issubset(params))
        self.assertTrue(set(op["inputSchema"]["properties"]).issubset(params))

        orig_argv = list(sys.argv)
        try:
            sys.argv = [str(ROOT / rel_path)]
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                rc = target()
        finally:
            sys.argv = orig_argv
        self.assertEqual(rc, 0)


if __name__ == "__main__":
    unittest.main()
