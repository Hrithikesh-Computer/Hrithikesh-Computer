# Research Index

This index distinguishes portfolio questions, implemented local references,
proofs of concept, completed experiments, and future research directions.
The projects are independent: they do not share a runtime or deployed service.

Canonical documents remain in their source repositories. Status labels describe
the repository evidence currently present, not production readiness or peer
review.

Project paths, implementation boundaries, and decision-record locations below
were checked against each project's `main` branch on 2026-12-20. The dated
default-branch commit SHAs and remote CI results, kept separate from local test
snapshots, are recorded in the [portfolio evidence ledger](EVIDENCE.md).

| Classification | Meaning |
|---|---|
| **Active research** | A question or hypothesis is being examined; findings may remain open. |
| **Implemented reference project** | A bounded implementation exists with local tests or a documented verification boundary. |
| **Proof of concept** | A focused implementation demonstrates a design idea without live-provider or production integration. |
| **Completed experiment** | A defined local or synthetic experiment has results and explicit limitations. |
| **Open question** | A useful question is identified, but there is no sufficient implementation or representative evidence. |
| **Future research** | Work is proposed for later; it is not represented as current implementation. |

A passing test validates only the behavior covered by that test. No
classification implies external acceptance, production use, or generalization.

## Research and Project Index

| ID | Investigation or project | Classification | Scope and evidence |
|---|---|---|---|
| **RN-001** | [Formal semantics of agent authority](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/01-agent-architecture/01-agent-authority-and-intent.md) | Active research | [A bounded authority evaluator](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/04-reference-implementation/authority_policy.py) and [local tests](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/tests/test_authority_policy.py) exist. Semantic alignment, authenticated enterprise authority, and production enforcement remain unimplemented. |
| **RN-002** | [Context boundaries beyond token windows](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/02-context-and-memory/01-beyond-token-windows.md) | Open question / future research | A context-lifecycle hypothesis is documented. There is no representative context workload, persistent context manager, or benchmark. The [deferral decision](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/docs/CONTEXT-LIFECYCLE-DECISION.md) records the current boundary. |
| **RN-003** | [Adaptive response delivery](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/03-production-lessons/01-adaptive-response-delivery.md) | Completed experiment | The repository records [bounded synthetic browser experiments](https://github.com/Hrithikesh-Computer/production-agentic-ai/tree/main/benchmarks/response-delivery/) and a [local reference implementation](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/04-reference-implementation/README.md). Reported production traces remain unavailable and are not independently verified. |
| **RN-004** | [Provider-independent LLM interfaces](https://github.com/Hrithikesh-Computer/llm-api-resilience/blob/main/README.md) | Proof of concept | The canonical client, capability policy, HTTP transport, and offline adapter tests are implemented on `main`. Live provider compatibility, retries, fallback, and production reliability are outside the POC. Start with the [architecture](https://github.com/Hrithikesh-Computer/llm-api-resilience/blob/main/docs/architecture.mmd), [transport implementation](https://github.com/Hrithikesh-Computer/llm-api-resilience/blob/main/src/llm_resilience/transport.py), [offline evaluation](https://github.com/Hrithikesh-Computer/llm-api-resilience/blob/main/docs/evaluations.md), and [evidence ledger](https://github.com/Hrithikesh-Computer/llm-api-resilience/blob/main/docs/EVIDENCE.md). |
| **RN-005** | [Evidence-based algorithm problem solving](https://github.com/Hrithikesh-Computer/hard-problems-polya/blob/main/README.md) | Implemented reference project | The repository implements a Pólya workflow, differential validation, tracking, and generated evidence checks. The [evidence ledger](https://github.com/Hrithikesh-Computer/hard-problems-polya/blob/main/docs/EVIDENCE.md), [tracker](https://github.com/Hrithikesh-Computer/hard-problems-polya/blob/main/tracker.md), and [problem template](https://github.com/Hrithikesh-Computer/hard-problems-polya/blob/main/TEMPLATE.md) document its limits. |
| **RN-006** | [Median and order-statistic contract variants](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/blob/main/README.md) | Implemented reference project | Partition and variant implementations, differential tests, and contract documentation are available on `main`. The [base contract](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/blob/main/README.md#base-contract), [transfer map](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/blob/main/docs/transfer-map.md), and [evidence ledger](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/blob/main/docs/EVIDENCE.md) define the verification boundary. |


## Governed Delegated Intelligence (GDI)

[GDI public research overview](GDI_RESEARCH_OVERVIEW.md) describes the early-stage research question, conceptual distinctions, candidate ALLOW / DENY / REFER protocol, proposed comparative study, related-work overlap, and explicit non-claims. It is a research statement, not a validated framework or independent evaluation.

## Portfolio and Evidence Infrastructure

These projects support navigation and evidence curation across the research
portfolio. They are included here as enabling infrastructure, not as
independent claims about the technical results of the source projects.

| Project | Classification | Scope and evidence |
|---|---|---|
| [Research Prerequisites](https://github.com/Hrithikesh-Computer/research-prerequisites) | Reference guide | Domain-agnostic research design, evidence appraisal, reproducibility, data management, and responsible practice. It is a learning and self-assessment resource, not a certification or validation of other projects. |
| [GitHub Research Visibility](https://github.com/Hrithikesh-Computer/github-research-visibility) | Engineering-intelligence workflow | Maintains the public project registry, typed relationship graph, source-linked evidence workflow, and human-reviewed portfolio/content drafts. Public repository activity is not proof of correctness, deployment, performance, or business impact; generated material remains subject to human approval. |
| [Engineering Portfolio](https://github.com/Hrithikesh-Computer/Hrithikesh-Computer) | Portfolio index | Provides public navigation to selected projects, this research index, and the portfolio evidence ledger. It is a presentation layer, not a source of technical implementation evidence. |

The [ecosystem integration guide](https://github.com/Hrithikesh-Computer/github-research-visibility/blob/main/docs/ECOSYSTEM_INTEGRATION.md)
is the canonical source for project identifiers, typed relationships,
data ownership, and synchronization boundaries. This index intentionally
summarizes rather than duplicates that registry.

## Engineering Decision Archives

Decisions remain in their originating repositories.

- **production-agentic-ai**: [architecture decision index](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/architecture/02-decisions/README.md)
  - [Response delivery](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/architecture/02-decisions/ADR-001-response-delivery.md)
  - [Approval evidence and signing](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/architecture/02-decisions/ADR-002-approval-signing.md)
  - [Context lifecycle deferral](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/architecture/02-decisions/ADR-003-context-lifecycle-deferral.md)
  - [Envelope versioning](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/architecture/02-decisions/ADR-004-envelope-versioning.md)
  - [Process-local state and resource bounds](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/architecture/02-decisions/ADR-005-process-local-state-and-resource-bounds.md)
- **llm-api-resilience**: the ADRs are published on `main`
  - [Canonical client port](https://github.com/Hrithikesh-Computer/llm-api-resilience/blob/main/docs/adr/ADR-001-canonical-client-port.md)
  - [Explicit capability policy](https://github.com/Hrithikesh-Computer/llm-api-resilience/blob/main/docs/adr/ADR-002-explicit-capability-policy.md)
  - [No implicit retries](https://github.com/Hrithikesh-Computer/llm-api-resilience/blob/main/docs/adr/ADR-003-no-implicit-retries.md)
- **hard-problems-polya**: [core and auxiliary tracks](https://github.com/Hrithikesh-Computer/hard-problems-polya/blob/main/docs/adr/ADR-001-core-and-auxiliary-tracks.md), [evidence-based solved status](https://github.com/Hrithikesh-Computer/hard-problems-polya/blob/main/docs/adr/ADR-002-evidence-based-solved-status.md), and [no skill score](https://github.com/Hrithikesh-Computer/hard-problems-polya/blob/main/docs/adr/ADR-003-no-skill-score.md)
- **median-two-sorted-arrays-polya**: [partition base contract](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/blob/main/docs/adr/ADR-001-partition-for-base-contract.md), [contract-specific variants](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/blob/main/docs/adr/ADR-002-keep-contract-specific-variants.md), and [no implicit normalization](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/blob/main/docs/adr/ADR-003-no-implicit-normalization.md)

## Negative Findings

- The previous context-classification fixture used a keyword heuristic that
  dropped rejected rationale and was removed rather than retained as
  representative evidence. See the [context lifecycle deferral](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/docs/CONTEXT-LIFECYCLE-DECISION.md).
- In the response-delivery experiment, earlier visible output did not
  guarantee faster completion. Framed delivery could complete later when it
  sent more bytes. This is synthetic, workload-specific evidence, not a general
  performance conclusion. See the [experiment report](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/03-production-lessons/01-adaptive-response-delivery.md).
- The LLM resilience POC is not evidence of live-provider compatibility,
  model quality, retry behavior, fallback availability, or production
  reliability. See its [limitations](https://github.com/Hrithikesh-Computer/llm-api-resilience/blob/main/README.md#limitations-and-non-goals).

## Future Research Directions

- Define a representative context lifecycle workload and retention policy
  before implementing a context manager or benchmark.
- Add reproducible live-provider checks only if provider accounts,
  credentials, and a documented compatibility scope become available.
- Compare agent authority decisions against representative real workflows
  only after semantic-alignment behavior and enforcement boundaries are
  defined and implemented.
- Extend algorithm evidence with independent re-solve records; repository
  status must remain separate from assumed external judge acceptance.
