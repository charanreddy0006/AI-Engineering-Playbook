"""Small retry primitive; production systems need deadlines, jitter and budgets."""
from collections.abc import Callable
from typing import TypeVar
import time

T = TypeVar("T")


def retry(operation: Callable[[], T], *, attempts: int = 3, base_delay: float = 0.1,
          retry_on: tuple[type[Exception], ...] = (Exception,),
          sleep: Callable[[float], None] = time.sleep) -> T:
    """Retry selected failures with bounded attempt count and exponential delays."""
    if attempts < 1:
        raise ValueError("attempts must be at least 1")
    if base_delay < 0:
        raise ValueError("base_delay cannot be negative")
    for attempt in range(attempts):
        try:
            return operation()
        except retry_on:
            if attempt == attempts - 1:
                raise
            sleep(base_delay * (2 ** attempt))
    raise RuntimeError("unreachable")
