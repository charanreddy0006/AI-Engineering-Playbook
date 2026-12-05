# Integrated Lab — Reliable Document Ingestion

## Goal
Build a local ingestion component that validates records, processes bounded batches
and retries only explicitly transient sink failures. It does not call an LLM, vector
database or external API.

## Suggested interface

```python
from collections.abc import Callable, Iterable
from ai_engineering_playbook.validation import TextRecord

class TransientSinkError(RuntimeError):
    pass

def ingest(records: Iterable[TextRecord],
           write_batch: Callable[[list[TextRecord]], None],
           *, batch_size: int = 64) -> int:
    """Return the number of successfully persisted records."""
    ...
```

## Requirements
1. Accept an iterable of validated `TextRecord` objects.
2. Process records in bounded batches.
3. Retry only `TransientSinkError`.
4. Preserve the final exception after retry exhaustion.
5. Log batch size and duration, never document text.
6. Test empty input, partial batches, transient failure and permanent failure.

Inject the sink callback so tests can use an in-memory fake. Keep provider-specific SDK
code out of the core pipeline.

## Definition of done
- [ ] Type hints and docstrings on public API.
- [ ] Explicit input validation.
- [ ] Memory bounded by batch size.
- [ ] Only selected transient errors retried.
- [ ] Success and failure paths tested.
- [ ] Operational logs contain no document contents.
- [ ] Limitations and extension points documented.

A production design would additionally need durable queues/checkpoints, idempotency,
dead-letter handling, concurrency control, metrics, tracing and operational runbooks.
Do not describe this small lab as production-ready infrastructure.
