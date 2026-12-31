from __future__ import annotations

import pytest

stray_desktop = pytest.importorskip("stray.stray_desktop")


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (None, "en"),
        ("", "en"),
        ("   ", "en"),
        ("pt", "pt"),
        (" PT ", "pt"),
        ("es", "es"),
    ],
)
def test_stt_language(monkeypatch, value, expected):
    if value is None:
        monkeypatch.delenv("STRAY_STT_LANGUAGE", raising=False)
    else:
        monkeypatch.setenv("STRAY_STT_LANGUAGE", value)
    assert stray_desktop._stt_language() == expected


def test_system_prompt_without_reply_language(monkeypatch):
    monkeypatch.delenv("STRAY_REPLY_LANGUAGE", raising=False)
    assert stray_desktop.Brain.system_prompt() == stray_desktop.Brain.SYSTEM


def test_system_prompt_with_reply_language(monkeypatch):
    monkeypatch.setenv("STRAY_REPLY_LANGUAGE", "Brazilian Portuguese")
    prompt = stray_desktop.Brain.system_prompt()
    assert prompt.startswith(stray_desktop.Brain.SYSTEM)
    expected_suffix = (
        "Always reply in Brazilian Portuguese, whatever language the request is in."
    )
    assert prompt.endswith(expected_suffix)


@pytest.mark.parametrize(
    ("text", "spoken"),
    [
        ("Hello, sir.", True),
        ("Привет, сэр.", True),  # Russian
        ("नमस्ते सर।", True),  # Hindi, Devanagari
        ("42.", True),
        ("...", False),  # punctuation only: nothing to say
        ("___ ", False),
    ],
)
def test_mouth_speaks_sentences_in_any_script(text, spoken):
    mouth = stray_desktop.Mouth.__new__(stray_desktop.Mouth)  # no voice threads
    mouth.q, mouth.gen = stray_desktop.queue.Queue(), 0
    mouth.say(text)
    assert (not mouth.q.empty()) == spoken
