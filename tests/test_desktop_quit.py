"""Tests that intentional Quit Stray flushes logs and exits cleanly with 0 (#173)."""

from __future__ import annotations

import sys
import types

import pytest

stray_desktop = pytest.importorskip("stray.stray_desktop")


def _run_app(
    monkeypatch: pytest.MonkeyPatch,
    *,
    set_done_in_widget: bool,
) -> list[tuple]:
    events: list[tuple] = []

    class _FakeIcon:
        def __init__(self, *_args, **_kwargs) -> None:
            pass

        def run_detached(self) -> None:
            pass

    class _FakeThread:
        def __init__(self, *_args, **_kwargs) -> None:
            pass

        def start(self) -> None:
            pass

    class _FakeWidget:
        def __init__(self, app) -> None:
            self._app = app

        def run(self) -> None:
            if set_done_in_widget:
                self._app.done = True

    monkeypatch.setitem(sys.modules, "pystray", types.SimpleNamespace(Icon=_FakeIcon))
    monkeypatch.setattr(stray_desktop.threading, "Thread", _FakeThread)
    monkeypatch.setattr(stray_desktop, "Widget", _FakeWidget)
    monkeypatch.setattr(
        stray_desktop.logging, "shutdown", lambda: events.append(("shutdown",))
    )
    monkeypatch.setattr(
        stray_desktop.os, "_exit", lambda code: events.append(("exit", code))
    )

    app = object.__new__(stray_desktop.StrayApp)
    app.done = False
    app._image = lambda _color: None
    app.menu = lambda: None
    app.run()
    return events


def test_quit_flushes_logs_and_exits_zero(monkeypatch: pytest.MonkeyPatch) -> None:
    assert _run_app(monkeypatch, set_done_in_widget=True) == [
        ("shutdown",),
        ("exit", 0),
    ]


def test_unexpected_widget_exit_does_not_force_exit_zero(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    assert _run_app(monkeypatch, set_done_in_widget=False) == []
