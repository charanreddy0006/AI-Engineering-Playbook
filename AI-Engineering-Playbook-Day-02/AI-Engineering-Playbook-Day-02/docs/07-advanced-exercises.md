# Advanced Python Engineering Exercises

## A — Object model
Create a nested mutable object, shallow-copy it and deep-copy it. Explain shared
identities and write a test that detects accidental aliasing.

## B — Lazy processing
Write a JSONL generator that yields one object at a time, reports malformed line
numbers, enforces a maximum record size and closes its file if iteration stops early.

## C — Interface-driven design
Define a `Protocol` for an embedding client. Implement a fake client for tests.
The application service should depend on the protocol, not a vendor SDK.

## D — Resilience
Extend retry with maximum delay, injected jitter, overall deadline and retry predicate.
Test that non-retryable errors escape immediately.

## E — Observability
Record accepted, rejected, retried and persisted counts. Never log document content,
credentials or raw prompts.

## F — Benchmarking
Compare eager and streaming processing on a reproducible synthetic dataset. Record
Python version, input size, elapsed time and peak traced allocations. Explain why a
microbenchmark may not predict production throughput.

## Review questions
1. Why is `is None` appropriate but `is` usually wrong for strings?
2. What state does a generator retain while suspended?
3. Why should retries catch selected exception types?
4. What does a frozen dataclass guarantee—and not guarantee?
5. Why do retries require timeouts and idempotency considerations?
6. Which tests validate software behavior, and which evaluate model quality?
