import os

import pytest

ud = pytest.importorskip("stray.stray_desktop")


def test_load_env_strips_matching_quotes_from_keys_file(tmp_path, monkeypatch):
    keys = tmp_path / "cloud-keys.env"
    keys.write_text(
        'STRAY_PROVIDER="openai"\nOPENAI_API_KEY=\'sk-abc\'\nSTRAY_API_BASE=""\n',
        encoding="utf-8",
    )
    monkeypatch.setattr(ud, "KEYS", keys)
    # load_env writes os.environ and PATH: give the test a private copy to restore
    monkeypatch.setattr(os, "environ", dict(os.environ))
    os.environ.pop("STRAY_PROVIDER", None)
    os.environ.pop("OPENAI_API_KEY", None)
    os.environ.pop("STRAY_API_BASE", None)

    ud.load_env()

    assert os.environ["STRAY_PROVIDER"] == "openai"
    assert os.environ["OPENAI_API_KEY"] == "sk-abc"
    assert "STRAY_API_BASE" not in os.environ  # empty quoted value is still empty
