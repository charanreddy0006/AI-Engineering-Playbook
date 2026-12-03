# Content Architecture

This document defines how knowledge is organized so the repository grows as a coherent engineering reference rather than a miscellaneous collection.

## Top-level domains

| Domain | Responsibility | Typical artifacts |
|---|---|---|
| `foundations/` | Programming, math, data, systems, and software engineering prerequisites | Explanations, exercises, implementations |
| `ai-engineering/` | ML, deep learning, LLMs, retrieval, agents, multimodal systems | Theory guides, code labs, evaluations |
| `production-engineering/` | Backend, testing, observability, security, reliability, operations | Reference implementations, runbooks |
| `infrastructure/` | Cloud, containers, orchestration, IaC, CI/CD | Deployment labs, configuration, architecture |
| `forward-deployed-engineering/` | Customer discovery, solution delivery, integrations, enterprise constraints | Playbooks, case studies, prototypes |
| `system-design/` | Distributed systems and end-to-end architecture | Design documents, diagrams, trade-off analyses |
| `hands-on-labs/` | Focused, executable learning exercises | Lab instructions, starter code, tests |
| `projects/` | Integrated systems demonstrating multiple domains | Complete project specifications and implementations |
| `roadmaps/` | Sequenced learning paths and competency maps | Prerequisites, milestones, outcomes |
| `research-and-resources/` | Papers, specifications, books, and selected references | Annotated bibliographies and reading notes |

## Content hierarchy

Use this hierarchy:
1. **Domain index:** explains scope and links to subtopics.
2. **Topic guide:** teaches concepts and engineering decisions.
3. **Lab:** gives a focused implementation exercise.
4. **Project:** integrates several topics into a coherent system.
5. **Reference:** records commands, APIs, formulas, or operational procedures.

Avoid duplicating the same explanation across multiple folders. Link to the canonical guide.

## Naming conventions

- Use lowercase kebab-case for folders and filenames.
- Prefer descriptive names such as `hybrid-retrieval.md`, not `notes2.md`.
- Keep one primary topic per guide.
- Place runnable code in a clearly named lab or project directory.
- Include a short `README.md` in each domain directory once it has meaningful content.

## Cross-linking

A topic guide should link to:
- Its prerequisites.
- Related concepts.
- A lab or implementation.
- Relevant system-design material.
- Evaluation or production guidance.
- Selected primary references.

## Avoiding content sprawl

Before creating a new page, search for an existing canonical page. Extend it when appropriate. Do not create folders merely to make the repository appear larger.
