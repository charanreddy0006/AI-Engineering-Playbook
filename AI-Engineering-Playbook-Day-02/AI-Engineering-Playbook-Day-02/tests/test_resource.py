import pytest
from ai_engineering_playbook.resource import ManagedResource


def test_cleanup_after_success():
    events = []
    with ManagedResource(lambda: events.append("open"), lambda: events.append("close")):
        events.append("work")
    assert events == ["open", "work", "close"]


def test_cleanup_after_exception_and_propagation():
    events = []
    with pytest.raises(ZeroDivisionError):
        with ManagedResource(lambda: events.append("open"), lambda: events.append("close")):
            1 / 0
    assert events == ["open", "close"]


def test_cannot_reenter():
    manager = ManagedResource(lambda: None, lambda: None)
    with manager:
        with pytest.raises(RuntimeError):
            manager.__enter__()
