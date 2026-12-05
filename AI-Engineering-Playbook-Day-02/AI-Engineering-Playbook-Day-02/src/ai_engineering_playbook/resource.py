"""Context-manager example demonstrating deterministic cleanup."""
from collections.abc import Callable
from types import TracebackType
from typing import Self


class ManagedResource:
    """Educational wrapper; prefer standard/vendor context managers in real systems."""
    def __init__(self, acquire: Callable[[], None], release: Callable[[], None]):
        self._acquire = acquire
        self._release = release
        self._entered = False

    def __enter__(self) -> Self:
        if self._entered:
            raise RuntimeError("resource manager cannot be re-entered")
        self._acquire()
        self._entered = True
        return self

    def __exit__(self, exc_type: type[BaseException] | None,
                 exc: BaseException | None,
                 traceback: TracebackType | None) -> bool:
        if self._entered:
            self._release()
            self._entered = False
        return False
