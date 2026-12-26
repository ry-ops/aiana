"""Mem0 sends memory text to a language model, so it must stay off until the user turns it on."""

import subprocess
import sys
import types

import pytest

from aiana.storage.mem0 import Mem0DisabledError, Mem0Storage


@pytest.fixture
def fake_mem0(monkeypatch):
    """A stand-in for the mem0 package that records what it was given."""
    calls = []

    class Memory:
        @classmethod
        def from_config(cls, config):
            calls.append(config)
            return cls()

    module = types.ModuleType("mem0")
    module.Memory = Memory
    monkeypatch.setitem(sys.modules, "mem0", module)
    monkeypatch.setenv("OPENAI_API_KEY", "placeholder")
    monkeypatch.delenv("AIANA_MEM0", raising=False)
    return calls


@pytest.mark.parametrize("value", [None, "", "false", "0", "no"])
def test_off_by_default_even_with_a_key(fake_mem0, monkeypatch, value):
    if value is not None:
        monkeypatch.setenv("AIANA_MEM0", value)
    with pytest.raises(Mem0DisabledError):
        Mem0Storage()
    assert fake_mem0 == []


@pytest.mark.parametrize("value", ["true", "TRUE", "1", "yes"])
def test_on_when_asked(fake_mem0, monkeypatch, value):
    monkeypatch.setenv("AIANA_MEM0", value)
    Mem0Storage()
    assert len(fake_mem0) == 1


def test_importing_aiana_does_not_load_mem0():
    code = "import sys, aiana.storage; sys.exit('mem0' in sys.modules)"
    assert subprocess.run([sys.executable, "-c", code]).returncode == 0
