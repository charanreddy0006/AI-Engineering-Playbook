# Iterators, Generators and Context Managers

An iterable can produce an iterator. An iterator implements `__iter__` and `__next__`;
it advances state and eventually raises `StopIteration`. Do not assume a consumed
iterator can be traversed again.

A generator function uses `yield`, suspending execution while retaining its local state.
This enables lazy pipelines and bounded-memory processing:

```python
def nonempty_lines(path):
    with open(path, encoding="utf-8") as stream:
        for line in stream:
            value = line.strip()
            if value:
                yield value
```

Lazy does not mean free: a generator making one network request per record can still
be slow. Production pipelines need batching, timeouts, concurrency limits and backpressure.

The `with` statement provides deterministic cleanup on both success and failure.
It is commonly used for files, locks, database transactions and client sessions.
Prefer established library context managers for real resources; avoid suppressing
exceptions unless suppression is explicitly part of the contract.

## Production checklist
- Define which component owns opening and closing each resource.
- Set timeouts for external operations.
- Avoid holding database connections during unrelated slow work.
- Ensure resource-owning generators are closed or fully consumed.
- Define cancellation and cleanup behavior for long-running jobs.

## Lab
Extend `streaming.py` with a JSONL iterator that reads one line at a time, includes
line numbers in parse errors, and has tests for empty files and malformed records.
