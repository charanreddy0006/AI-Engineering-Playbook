import pytest
from ai_engineering_playbook.retry import retry


def test_retries_then_succeeds():
    calls, delays = 0, []
    def operation():
        nonlocal calls
        calls += 1
        if calls < 3:
            raise TimeoutError("temporary")
        return "ok"
    assert retry(operation, attempts=3, base_delay=.2, retry_on=(TimeoutError,),
                 sleep=delays.append) == "ok"
    assert delays == [.2, .4]


def test_reraises_final_exception():
    def fail():
        raise TimeoutError("still failing")
    with pytest.raises(TimeoutError, match="still failing"):
        retry(fail, attempts=2, retry_on=(TimeoutError,), sleep=lambda _: None)


def test_does_not_retry_unselected_exception():
    with pytest.raises(KeyError):
        retry(lambda: {}["missing"], attempts=4, retry_on=(TimeoutError,),
              sleep=lambda _: None)


@pytest.mark.parametrize("attempts,delay", [(0, 1), (2, -1)])
def test_invalid_parameters(attempts, delay):
    with pytest.raises(ValueError):
        retry(lambda: 1, attempts=attempts, base_delay=delay)
