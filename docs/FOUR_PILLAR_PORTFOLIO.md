# Production AI Systems Engineering — Four-Pillar Portfolio

**Positioning:** Designing reliable, observable and controllable AI systems.

This document is the portfolio's navigation and case-study index. It connects each technical pillar to public, inspectable work without implying that separate repositories form one deployed platform. Professional work at 9NEXUS is described separately; no employer source code, private architecture, customer data, or confidential outcomes are included here.

## 1. Agentic systems and orchestration

**Primary project:** [production-agentic-ai](https://github.com/Hrithikesh-Computer/production-agentic-ai)

**Engineering question:** How should an agentic workflow preserve authority, approval, state and auditability when execution can fail or become stale?

**Implemented evidence**
- A synthetic CRM approval workflow separates requester and reviewer authority.
- The reference workflow checks authority, expiry and record version before a conditional write.
- A SQLite-backed validation contract covers approval, scope, expiry, stale state, policy drift, concurrency, recovery, replay, rejection and execution.
- An interactive browser simulator demonstrates five deterministic synthetic scenarios.

**Evidence to inspect:** [Showcase](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/docs/SHOWCASE.md) · [Evidence ledger](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/docs/EVIDENCE.md) · [Validation contract](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/prototypes/crm_operational_copilot/VALIDATION-CONTRACT.md)

**Boundary:** The simulator uses synthetic data. The local reference implementations are not a deployed end-to-end agent, live CRM, enterprise identity integration, or production audit service.

## 2. LLM infrastructure and provider abstraction

**Primary project:** [llm-api-resilience](https://github.com/Hrithikesh-Computer/llm-api-resilience)

**Engineering question:** How can application code depend on stable model-provider contracts without silently inheriting provider-specific behavior?

**Implemented evidence**
- Canonical request, response and client interfaces separate application contracts from provider wire formats.
- Capability policies constrain supported fields and prevent reserved tool-execution options from being enabled through vendor passthrough.
- HTTPS transport applies request/response size bounds, same-origin redirect restrictions and normalized failure handling.
- Offline contract tests exercise adapters using deterministic fixtures and fake transports.

**Evidence to inspect:** [Architecture](https://github.com/Hrithikesh-Computer/llm-api-resilience/blob/main/docs/architecture.mmd) · [Evidence ledger](https://github.com/Hrithikesh-Computer/llm-api-resilience/blob/main/docs/EVIDENCE.md) · [Reliability boundaries](https://github.com/Hrithikesh-Computer/llm-api-resilience/blob/main/docs/reliability.md)

**Boundary:** Offline tests do not prove live provider compatibility, model quality, production latency, automatic retries, circuit breaking, cancellation, or provider fallback.

## 3. Reliability, observability and evaluation

**Primary projects:** [production-agentic-ai](https://github.com/Hrithikesh-Computer/production-agentic-ai) · [llm-api-resilience](https://github.com/Hrithikesh-Computer/llm-api-resilience)

**Engineering question:** Can important system guarantees be expressed as contracts, exercised under negative conditions, and tied to reproducible evidence?

**Implemented evidence**
- Agent workflow tests cover stale state, revoked authority, replay and recovery cases.
- Provider-boundary tests cover malformed responses, oversized payloads, insecure URLs, redirects and failure normalization.
- Evidence ledgers distinguish tested local behavior from unverified operational claims.
- Architecture and reliability notes record deliberate omissions rather than implying features that are not implemented.

**Evidence to inspect:** [Agentic evaluation](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/docs/evaluations.md) · [LLM reliability notes](https://github.com/Hrithikesh-Computer/llm-api-resilience/blob/main/docs/reliability.md) · [LLM observability notes](https://github.com/Hrithikesh-Computer/llm-api-resilience/blob/main/docs/observability.md)

**Boundary:** These are bounded local tests and documented evidence. They do not establish production SLOs, distributed-system behavior, end-to-end tracing coverage, customer impact, or deployment maturity.

## 4. Research intelligence and engineering automation

**Primary project:** [github-research-visibility](https://github.com/Hrithikesh-Computer/github-research-visibility)

**Engineering question:** How can engineering activity become traceable knowledge and useful portfolio material without turning generated text into unreviewed claims?

**Implemented evidence**
- Configured public repository activity is normalized into source-linked engineering records.
- Evidence analysis and cross-project knowledge mapping produce review-only portfolio and content drafts.
- A canonical public project registry and typed relationship graph feed the portfolio website and the manually published GitHub Pages showcase.
- Exact-revision human approval gates content publication; private operational state remains in a separate private repository.

**Evidence to inspect:** [End-to-end guide](https://github.com/Hrithikesh-Computer/github-research-visibility/blob/main/docs/END_TO_END_USER_GUIDE.md) · [Ecosystem integration](https://github.com/Hrithikesh-Computer/github-research-visibility/blob/main/docs/ECOSYSTEM_INTEGRATION.md) · [Cross-repository quality gate](https://github.com/Hrithikesh-Computer/github-research-visibility/blob/main/docs/CROSS_REPOSITORY_QUALITY_GATE.md)

**Boundary:** Public GitHub activity is not proof of correctness, deployment, performance or business impact. Generated material remains draft-only until the required human approval and explicit publishing workflow.

## Supporting correctness practice

[hard-problems-polya](https://github.com/Hrithikesh-Computer/hard-problems-polya) and [median-two-sorted-arrays-polya](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya) support the four pillars through problem decomposition, invariants, correctness arguments and differential testing. They are supporting correctness studies, not substitutes for AI-systems implementation evidence.

## Integrated runnable reference

[**Four-Pillar Production AI Systems Reference**](https://github.com/Hrithikesh-Computer/production-agentic-ai/tree/main/examples/four-pillar-reference)

A local integration exercise composes the provider adapter, synthetic authority evaluator, approval gate, execution-time revocation check, low-cardinality instrumentation, and deterministic tests. It provides three reproducible scenarios: dry-run, approved synthetic execution, and revoked-authority denial.

**Evidence boundary:** the provider is a deterministic fake; the mutation is in-memory; telemetry uses a recording tracer. No live model, CRM, identity provider, OTLP collector, or production system is contacted. The integration demonstrates local composability, not a deployed platform.

## Detailed case studies

These case studies are written from repository evidence and preserve the distinction between local demonstrations, proof-of-concept work, and production validation.

- [Agent authority and recovery](case-studies/agent-authority-and-recovery.md) — execution-time authority checks, approval boundaries, stale state, and recovery.
- [LLM provider contracts](case-studies/llm-provider-contracts.md) — canonical interfaces, capability policy, bounded transport, and offline verification.
- [Research intelligence and evidence](case-studies/research-intelligence-and-evidence.md) — source-linked engineering knowledge, public registry, review gates, and human-controlled publication.

## How to evaluate this portfolio

1. Start with the linked showcase or README for each project.
2. Run the documented local examples and tests where practical.
3. Read the evidence ledger and explicit limitations before drawing conclusions.
4. Separate professional experience, public reference implementations, synthetic demonstrations and production validation.
5. Treat missing live integration, operational metrics or external validation as open work—not as implied achievements.

**Engineering standard:** explicit contracts over implicit assumptions; observable failures over happy-path-only demonstrations; reproducible evidence over unsupported claims.
