"""Tests for speech configuration."""

from stray.core.config import SpeechConfig, StrayConfig


def test_speech_config_defaults():
    cfg = SpeechConfig()
    assert cfg.backend == "auto"
    assert cfg.model == "base"
    assert cfg.language == ""
    assert cfg.device == "auto"
    assert cfg.compute_type == "float16"


def test_stray_config_has_speech():
    cfg = StrayConfig()
    assert hasattr(cfg, "speech")
    assert isinstance(cfg.speech, SpeechConfig)
    assert cfg.speech.backend == "auto"


def test_stray_system_has_speech_backend():
    """StraySystem has a speech_backend attribute."""
    from stray.system import StraySystem

    assert "speech_backend" in StraySystem.__dataclass_fields__
