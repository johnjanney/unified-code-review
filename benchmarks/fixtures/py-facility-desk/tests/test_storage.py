# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
"""Storage paths stay under the root."""
import pytest

from fdesk.core import storage


def test_safe_join_rejects_escape():
    with pytest.raises(ValueError):
        storage.safe_join("1", "..", "..", "etc", "passwd")


def test_save_ignores_supplied_directories(tmp_path, monkeypatch):
    monkeypatch.setattr(storage, "ROOT", tmp_path)
    key = storage.save(7, "../../evil.png", b"x")
    assert key.startswith("7/") and key.endswith(".png") and ".." not in key
