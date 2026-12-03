# Security Policy

## Scope

This repository contains educational material, code examples, labs, and reference architectures. Not every example is intended for production use.

## Reporting a vulnerability

Do not publish exploitable vulnerabilities, secrets, access tokens, private keys, or sensitive customer data in a public issue.

Use GitHub's **Private vulnerability reporting** feature if it is enabled for this repository. Otherwise, contact the maintainers privately using the contact details on the repository profile.

Include:
- A concise description of the issue.
- Affected file, component, or version.
- Reproduction steps or a proof of concept that does not expose real data.
- Potential impact and suggested mitigation, if known.

## Safe contribution rules

- Never commit credentials or real customer data.
- Use environment variables or secret managers for credentials.
- Use synthetic data in examples and tests.
- Pin dependencies when reproducibility or supply-chain risk requires it.
- Document authentication, authorization, and trust boundaries.
- Treat model output, retrieved documents, and tool responses as untrusted input.
- Clearly label intentionally vulnerable security exercises.

## Educational code warning

Examples must identify security-sensitive shortcuts. A simplified demonstration must not be presented as a secure production implementation.
