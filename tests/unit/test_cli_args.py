"""CLI argument validators for `diff` (margin / min-samples) and backend wiring."""

import argparse

import pytest

from replaygate.cli import _backend, _nonneg_float, _pos_int


def test_nonneg_float_rejects_negative_nan_and_inf():
    for bad in ("-1", "nan", "inf", "-inf"):
        with pytest.raises(argparse.ArgumentTypeError):
            _nonneg_float(bad)
    assert _nonneg_float("0") == 0.0
    assert _nonneg_float("0.2") == 0.2


def test_pos_int_requires_at_least_one():
    for bad in ("0", "-3"):
        with pytest.raises(argparse.ArgumentTypeError):
            _pos_int(bad)
    assert _pos_int("1") == 1


# --- --endpoint threading (regression: CLI exposes no endpoint override) ---

def test_endpoint_threads_to_ollama_host(monkeypatch):
    import replaygate.backends.ollama as ol
    monkeypatch.setattr(ol, "ollama_available", lambda host=ol.DEFAULT_HOST: True)
    b = _backend("ollama", {}, "llama3", None, endpoint="http://gpu-box:11434")
    assert b.host == "http://gpu-box:11434"


def test_ollama_endpoint_defaults_when_unset(monkeypatch):
    import replaygate.backends.ollama as ol
    monkeypatch.setattr(ol, "ollama_available", lambda host=ol.DEFAULT_HOST: True)
    b = _backend("ollama", {}, "llama3", None, endpoint=None)
    assert b.host == ol.DEFAULT_HOST


def test_endpoint_threads_to_cloud_base_url():
    url = "http://localhost:8000/v1/chat/completions"
    b = _backend("openai", {}, "gpt-4o-mini", None, endpoint=url)
    assert b.url == url


def test_cloud_endpoint_defaults_to_provider_url():
    b = _backend("anthropic", {}, None, None, endpoint=None)
    assert b.url == "https://api.anthropic.com/v1/messages"
