#!/usr/bin/env python3
"""Chat NDJSON is browser → Traefik HTTPRoute / → UI nginx /v1/. Empty timeouts
mean Traefik still uses the Gateway default and Studio shows network error."""
from pathlib import Path
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
YAML = ROOT / "docs" / "freya-authentik-forward-auth.yaml"
MIN_SEC = 300


def _docs() -> list[str]:
    text = YAML.read_text()
    docs = [
        d for d in text.split("---") if re.search(r"(?m)^kind: HTTPRoute\s*$", d)
    ]
    if not docs:
        raise AssertionError("missing HTTPRoute in " + str(YAML))
    return docs


def _rule_block(doc: str, path: str) -> str:
    """Slice from this exact path value through the next `  - matches:` or EOF."""
    m = re.search(rf"(?m)^[ \t]*value: {re.escape(path)}[ \t]*$", doc)
    if not m:
        raise AssertionError(f"HTTPRoute missing path {path}")
    rest = doc[m.start():]
    nxt = rest.find("\n  - matches:", 1)
    return rest if nxt < 0 else rest[:nxt]


def _timeout_secs(block: str, field: str) -> int:
    m = re.search(rf"{field}:\s*(\d+)s", block)
    if not m:
        raise AssertionError(f"{field} missing on rule")
    return int(m.group(1))


class FreyaHTTPRouteTimeouts(unittest.TestCase):
    def test_ui_and_api_rules_wait_for_long_generate(self):
        doc = _docs()[0]
        for path in ("/", "/api"):
            block = _rule_block(doc, path)
            req = _timeout_secs(block, "request")
            back = _timeout_secs(block, "backendRequest")
            self.assertGreaterEqual(req, MIN_SEC, f"{path} request {req}s")
            self.assertGreaterEqual(back, MIN_SEC, f"{path} backendRequest {back}s")


if __name__ == "__main__":
    r = unittest.main(verbosity=2, exit=False)
    sys.exit(0 if r.result.wasSuccessful() else 1)
