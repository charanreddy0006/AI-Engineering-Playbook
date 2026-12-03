# Engineering Standards

These standards define what "advanced" means in this repository. A topic is not complete merely because it has a definition and a code snippet.

## 1. Required engineering dimensions

### Theory and internals
Explain the problem, assumptions, terminology, mathematical foundations where relevant, algorithms, data structures, protocols, internal mechanisms, and relevant complexity. Show the reasoning behind important claims.

### Implementation
Provide a reproducible implementation path: prerequisites, environment, dependencies, source layout, configuration, code, input/output examples, error handling, and tests. Prefer small coherent modules over one oversized script.

### Evaluation
Define what success means. Include suitable correctness tests, metrics, baselines, test data characteristics, and limitations. For AI systems, distinguish model quality from system quality.

### Production engineering
Where applicable, cover deployment topology, scaling, resilience, observability, security, privacy, cost, latency, capacity, rollback, and operational ownership.

### Engineering judgment
Compare viable alternatives. Explain trade-offs and identify when a technique is inappropriate. Include failure modes and debugging approaches.

## 2. Code quality

- Use clear names, type hints, and focused functions.
- Separate configuration, domain logic, infrastructure, and interfaces.
- Handle errors explicitly; do not silently swallow exceptions.
- Avoid hard-coded secrets, paths, and environment-specific values.
- Include tests for normal, boundary, and failure cases.
- Provide deterministic seeds when they meaningfully improve reproducibility.
- Record dependency and runtime versions.
- Add comments for reasoning, invariants, or non-obvious behavior—not line-by-line narration.

## 3. AI-specific requirements

For machine learning and AI content, document as relevant:
- Dataset provenance, licensing, schema, and limitations.
- Train/validation/test separation and leakage prevention.
- Baselines and evaluation methodology.
- Model, prompt, embedding, and index versions.
- Retrieval and generation metrics separately.
- Human evaluation where automated metrics are insufficient.
- Hallucination, prompt injection, data leakage, and unsafe tool-use risks.
- Latency, throughput, token usage, and cost.
- Reproducibility limits caused by hosted models or changing APIs.

## 4. Production claims

Use precise labels:
- **Concept demonstration:** illustrates one idea; not hardened.
- **Local working implementation:** runs locally with documented setup.
- **Deployable reference implementation:** includes deployment configuration and operational considerations.
- **Production case study:** includes evidence, constraints, monitoring, and failure handling.

Never call an example production-ready solely because it runs.

## 5. Documentation quality gate

A substantial guide should answer:
1. What problem does this solve?
2. Why does the approach work?
3. How does it work internally?
4. How can a reader implement it?
5. How do we know the implementation is correct?
6. What breaks, and how do we diagnose it?
7. What are the trade-offs and alternatives?
8. What changes when it is deployed?
9. What should the reader build or investigate next?

Not every question applies equally to every topic. Explain exclusions rather than forcing irrelevant sections.
