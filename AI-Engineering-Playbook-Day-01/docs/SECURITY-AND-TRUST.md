# Security and Trust Principles for AI Systems

AI applications introduce security boundaries beyond ordinary application input validation.

## Trust boundaries to document

- User input and uploaded files.
- Retrieved documents and external web content.
- Model-generated text and structured output.
- Tool calls and actions with side effects.
- Third-party APIs and integrations.
- Tenant boundaries and authorization context.
- Logs, traces, prompts, and evaluation datasets.

## Baseline controls

- Enforce authorization in application code, not in prompts.
- Validate and constrain tool arguments.
- Apply least privilege to tools, credentials, and service identities.
- Treat retrieved content as untrusted data.
- Separate instructions from data and defend against prompt injection.
- Use explicit approval for high-impact actions.
- Redact secrets and sensitive information from logs.
- Apply tenant-aware filtering before retrieval results reach a model.
- Set limits for file size, tokens, runtime, and external requests.
- Test abuse cases and failure paths, not only happy paths.

## Required analysis for relevant projects

Document the assets, actors, trust boundaries, threats, mitigations, residual risks, and incident signals. Security controls should be tested where possible.
