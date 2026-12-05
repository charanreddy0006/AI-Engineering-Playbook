# Testing and Quality Engineering for AI Systems

## Test layers
- Unit: deterministic validation, transformations and policy logic.
- Integration: databases, queues, storage and model-provider adapters.
- Contract: assumptions about external API schemas and behavior.
- End-to-end: a small number of critical user journeys.
- Evaluation: model/task quality against versioned datasets and rubrics.

Use pytest parametrization for boundaries, fixtures for reusable setup/teardown and
mocks at system boundaries. Test timeouts, retries, cleanup and failure paths. Keep
tests deterministic by injecting clocks, random sources and sleep functions.

A passing unit-test suite does not establish model quality. Track dataset and prompt
versions, model configuration, task metrics, human review, latency percentiles,
token usage, cost per successful task, safety behavior and regression slices.

```bash
pytest --cov=ai_engineering_playbook --cov-report=term-missing
ruff check .
mypy src
```

Coverage is a signal, not proof of correctness. Mocking a model provider validates your
software contract, not retrieval relevance or model answer quality.

## Exercises
1. Add tests for transient success and retry exhaustion.
2. Add integration tests using temporary JSONL files.
3. Design an evaluation record schema with case ID, dataset version, model version,
   metrics and reviewer notes.
4. Explain why provider mocks cannot validate retrieval relevance.
