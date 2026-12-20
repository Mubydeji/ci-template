import pytest

from app.greet import greet


def test_greet_returns_greeting():
    assert greet("Muby") == "Hello, Muby"


def test_greet_rejects_empty_name():
    with pytest.raises(ValueError):
        greet("   ")
