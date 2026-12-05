# Exceptions, Logging and Configuration

Raise exceptions that communicate failure categories. Preserve causal context with
`raise DomainError(...) from exc`. Catch exceptions at boundaries where you can recover,
add useful context or translate the error. Avoid `except Exception: pass`, using `None`
for unrelated failures, and logging the same exception at every layer.

Retries are appropriate for selected transient failures, not validation errors or bugs.
Production retry policy should consider exponential backoff, jitter, deadlines, retry
budgets, server retry hints, idempotency keys and circuit breakers. The included retry
helper is intentionally small and educational, not a complete distributed policy.

Use `logging` rather than `print` in services. Include request/job identifiers, model
name and latency where useful. Never log credentials, tokens, raw personal data or
entire prompts by default.

Configuration should be explicit and validated at startup. Keep environment-specific
settings separate and store secret values in a secret manager or secure environment
injection. `.env.example` documents names only; never commit real `.env` files.

## Lab
Extend `Settings` with a maximum batch size and feature flag. Test invalid values.
Add logging configuration and verify log records in tests without depending on terminal output.
