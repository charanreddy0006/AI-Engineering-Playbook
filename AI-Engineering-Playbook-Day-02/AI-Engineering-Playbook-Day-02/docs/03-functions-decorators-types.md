# Functions, Closures, Decorators and Types

Functions are first-class objects: they can be passed, stored and returned. This
supports callbacks, dependency injection and policy composition.

```python
def make_multiplier(factor: int):
    def multiply(value: int) -> int:
        return value * factor
    return multiply

triple = make_multiplier(3)
assert triple(4) == 12
```

Closures retain bindings from an enclosing scope. Watch for late binding when creating
closures inside loops; use a factory or bind the current value explicitly.

Decorators wrap callables to add cross-cutting behavior. Use `functools.wraps` to preserve
metadata. Keep decorators small: they can obscure control flow, alter signatures and
complicate debugging.

Type hints document contracts and support static analysis; they are not automatic
runtime validation. Useful tools include `Protocol` for structural interfaces,
`TypedDict` for dictionary records, `dataclass` for value containers, `Enum` for finite
states and `NewType` for logically distinct identifiers.

A frozen dataclass prevents ordinary field reassignment, but does not make nested
mutable objects deeply immutable. Validate data at trust boundaries, especially data
from users, APIs, files and model outputs.

## Exercises
1. Write a decorator that logs failures and re-raises the original exception.
2. Define a `Protocol` for an embedding client and create a fake test implementation.
3. Define a frozen document-chunk dataclass with validated ID and text.
4. Run a type checker and resolve meaningful errors rather than silencing them.
