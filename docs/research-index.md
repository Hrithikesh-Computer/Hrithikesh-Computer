# Research Index

A public index of questions, investigations, experiments, decisions, and
published findings across the independent portfolio projects. Linked
documents remain canonical in their project repositories; this page does not
imply that the projects share a runtime or that every question has been
answered.

## Research status

Status describes the current stage of an investigation, not the strength of
every claim in its document.

| Status | Meaning |
|---|---|
| **Question** | A problem is identified; background research or a method is not yet documented. |
| **Exploring** | Existing approaches, assumptions, and constraints are being examined. |
| **Hypothesis** | A proposed explanation or approach is stated and remains open to challenge. |
| **Experimenting** | A defined experiment is being run or its results are being analyzed. |
| **Validated** | A specific claim is supported within stated conditions by reproducible evidence. This does not imply general or production validity. |
| **Published** | A write-up is available with its method, evidence, limitations, and open questions. Publication alone does not mean validation or peer review. |

Statuses may be revisited as evidence changes. A passing test validates only
the behavior covered by that test; it does not validate broader system claims.

## 01 · Intelligent Systems

| ID | Investigation | Status | Scope |
|---|---|---|---|
| **RN-001** | [Formal semantics of agent authority](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/01-agent-architecture/01-agent-authority-and-intent.md) | Hypothesis | Architecture analysis with a bounded local policy evaluator. Semantic alignment and production enforcement are not established. |
| **RN-002** | [Context boundaries beyond token windows](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/02-context-and-memory/01-beyond-token-windows.md) | Exploring | Context lifecycle, retention, and evaluation questions; see the linked decision record for why a representative prototype was deferred. |

## 02 · Systems Engineering

| ID | Investigation | Status | Scope |
|---|---|---|---|
| **RN-003** | [Adaptive response delivery](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/03-production-lessons/01-adaptive-response-delivery.md) | Published | Includes bounded synthetic browser experiments. Reported production traces are unavailable and are not independently verified. |
| **RN-004** | [Provider-independent LLM interfaces](https://github.com/Hrithikesh-Computer/llm-api-resilience/tree/docs/llm-readme) | Exploring | A proof of concept for canonical request boundaries and provider adaptation. The linked work is on a non-default branch and is not represented as default-branch evidence. |

## 03 · Algorithms & Mathematics

No separate numbered research note is published yet. Current project work is
available in [hard-problems-polya](https://github.com/Hrithikesh-Computer/hard-problems-polya)
and [median-two-sorted-arrays-polya](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya).
Their READMEs and evidence ledgers describe the implemented work and its
verification limits.

## 04 · Philosophy & Systems Thinking

These are areas of personal interest, not currently published research
investigations. No findings are claimed here.

## What Didn't Work / Negative Findings

- A previous context-classification fixture used a keyword heuristic that
  dropped rejected rationale. The fixtures and tests were removed rather than
  presented as representative evidence. See the [context lifecycle decision](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/docs/CONTEXT-LIFECYCLE-DECISION.md).
- In the bounded response-delivery experiment, earlier visible output did not
  guarantee faster completion: framed delivery could complete later when it
  sent more bytes. This is workload-specific synthetic evidence, not a general
  performance conclusion. See the [experiment report](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/03-production-lessons/01-adaptive-response-delivery.md).

Negative findings are recorded with their conditions and evidence. An absent
result is not treated as proof that an approach failed.

## Engineering Decision Archive

Decision records remain in their originating projects to preserve context and
avoid duplicate copies.

- **production-agentic-ai**: [canonical ADR index](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/architecture/02-decisions/README.md), including [response delivery](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/architecture/02-decisions/ADR-001-response-delivery.md), [approval evidence and signing](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/architecture/02-decisions/ADR-002-approval-signing.md), and [context lifecycle deferral](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/architecture/02-decisions/ADR-003-context-lifecycle-deferral.md).
- **llm-api-resilience**: [ADR index on the `docs/llm-readme` branch](https://github.com/Hrithikesh-Computer/llm-api-resilience/tree/docs/llm-readme/docs/adr), covering the canonical client port, capability policy, and explicit retry behavior. These decisions are not presented as part of the default branch.

## Publication Format

Substantial notes should identify their stable ID and include:

1. Problem statement and why it matters.
2. Assumptions, constraints, and relevant prior approaches.
3. Hypothesis or question, clearly distinguished from findings.
4. Method, experiment, or thought experiment.
5. Results and evidence links, including negative results.
6. Limitations and threats to validity.
7. Conclusion, separated from speculation.
8. References and open questions.

## Reproducibility Checklist

- [ ] State the research question.
- [ ] Record assumptions and constraints.
- [ ] Compare relevant existing approaches.
- [ ] Provide a reproducible test or experiment when applicable.
- [ ] Link evidence, measurements, and environment details.
- [ ] Document limitations and threats to validity.
- [ ] Attribute sources and references.
- [ ] Separate supported conclusions from hypotheses.

## Stable Identifiers

Identifiers are assigned in this index and should remain stable when titles
or conclusions evolve. Existing project-local ADR numbers remain scoped to
their repository.

| Prefix | Use |
|---|---|
| **RN** | Research note |
| **EI** | Engineering investigation |
| **EXP** | Experiment |
| **ADR** | Architecture decision record; scoped by repository |
| **TP** | Technical publication |
