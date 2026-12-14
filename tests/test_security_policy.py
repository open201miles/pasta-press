# SPDX-License-Identifier: MIT
"""Contract test: SECURITY.md keeps a working report path while private reporting is disabled."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "https://github.com/open201miles/pasta-press"


def test_security_contact_fallback_is_detail_free_and_mailbox_free():
    text = (ROOT / "SECURITY.md").read_text(encoding="utf-8")
    assert f"{REPO}/security/advisories/new" in text
    assert f"{REPO}/issues/new?title=Security%20contact%20request" in text
    assert "no vulnerability\ndetails" in text
    assert "no monitored security mailbox" in text
    assert "best-effort maintainer targets" in text
    for dead in ("@ellmos.ai", "@open-bricks.org", "@lukasgeiger.com"):
        assert dead not in text
