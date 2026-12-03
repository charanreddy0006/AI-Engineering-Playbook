# Reproducibility and Validation

Reproducibility is an engineering requirement, not a decorative badge.

## For code examples

Document:
- Supported operating systems and runtime versions.
- Dependency installation steps.
- Required environment variables using an `.env.example` file with dummy values.
- Exact command to run the example.
- Expected output or observable behavior.
- Test command and known limitations.

## For experiments and benchmarks

Record:
- Hardware and runtime environment where relevant.
- Dataset source, version, license, and preprocessing.
- Train/validation/test split methodology.
- Random seeds where applicable.
- Model and dependency versions.
- Hyperparameters and evaluation procedure.
- Baseline results and measurement uncertainty.
- What was not controlled or reproduced.

## For hosted AI services

Hosted models and APIs may change. Record:
- Provider and model identifier.
- API version and date tested.
- Relevant generation parameters.
- Prompt or configuration version.
- Evaluation dataset and method.
- Rate limits, cost assumptions, and known provider dependencies.

Do not claim exact reproducibility when the underlying service is nondeterministic or mutable.
