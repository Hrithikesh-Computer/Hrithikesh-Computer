# Ritikesh Nimje

![Investigating Systems. Engineering Answers.](assets/portfolio-social-preview.png)

**Independent Researcher · Systems Engineering · Applied AI**

I investigate complex engineering problems, build bounded reference
architectures, and evaluate reliability, agentic systems, LLM infrastructure,
and correctness. My work turns technical questions into documented
experiments, reproducible checks, and explicit evidence about what remains
unknown or unverified.

[Read the research index](docs/research-index.md) ·
[Review the evidence ledger](docs/EVIDENCE.md)

---

## Research & Engineering Focus

- **Agentic systems** — Authority, approval workflows, context boundaries,
  recovery, observability, and failure modes.
- **LLM infrastructure** — Provider-independent interfaces, capability
  negotiation, transport boundaries, normalized failures, and offline tests.
- **Systems reliability** — Contracts, state transitions, trust boundaries,
  degradation, and evidence-based validation.
- **Algorithms & correctness** — Partition methods, order statistics,
  invariants, differential testing, and proof trade-offs.

These areas are investigated separately. The projects below are not one
deployed runtime or a claim of production experience.

---

## Selected Work

### Agentic Systems & Reliability

[**production-agentic-ai**](https://github.com/Hrithikesh-Computer/production-agentic-ai)

A research-oriented handbook and local reference workspace for agent authority,
approval boundaries, context management, recovery, observability, and
responsible system design.

The repository includes bounded local implementations and synthetic
experiments. It does not provide a production agent runtime, live model
integration, live CRM integration, or customer-outcome evidence.

[Repository](https://github.com/Hrithikesh-Computer/production-agentic-ai) ·
[Evidence](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/docs/EVIDENCE.md) ·
[Architecture decisions](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/architecture/02-decisions/README.md)

### LLM Infrastructure

[**llm-api-resilience**](https://github.com/Hrithikesh-Computer/llm-api-resilience)

A proof of concept for isolating application code from provider-specific
wire formats and changing model capabilities.

The project examines canonical interfaces, capability profiles, transport
boundaries, normalized errors, and deterministic offline evaluation. It is
not a production-ready client or a live-provider compatibility study.

[Repository](https://github.com/Hrithikesh-Computer/llm-api-resilience) ·
[Evidence](https://github.com/Hrithikesh-Computer/llm-api-resilience/blob/main/docs/EVIDENCE.md) ·
[Decision records](https://github.com/Hrithikesh-Computer/llm-api-resilience/tree/main/docs/adr)

### Algorithms & Correctness

[**median-two-sorted-arrays-polya**](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya)

An investigation of median and order-statistic algorithms under different
input, access, weighting, update, and approximation contracts.

[Repository](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya) ·
[Evidence](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/blob/main/docs/EVIDENCE.md)

Current CI snapshot: 86 passed, 0 failed, 0 skipped, 0 xfailed; 94.62%
statement coverage on Python 3.12 and 3.13; verified 2026-12-17.

[**hard-problems-polya**](https://github.com/Hrithikesh-Computer/hard-problems-polya)

A Pólya-based problem-solving environment that uses notes, simpler references,
differential tests, correctness arguments, and independent re-solving to
evaluate algorithmic work.

[Repository](https://github.com/Hrithikesh-Computer/hard-problems-polya) ·
[Evidence](https://github.com/Hrithikesh-Computer/hard-problems-polya/blob/main/docs/EVIDENCE.md)

---

## How I Work

1. **Frame the question** — Identify the actual problem, assumptions,
   constraints, and failure conditions.
2. **Study the system** — Compare alternatives and map trust boundaries,
   state, interfaces, and responsibilities.
3. **Build a bounded reference** — Implement the smallest useful artifact
   that can test a specific claim.
4. **Experiment and verify** — Use deterministic boundaries, differential
   tests, negative findings, proofs, or reproducible measurements where
   applicable.
5. **Document the evidence** — Record results, limitations, unresolved
   questions, and decisions without converting an experiment into a broader
   production claim.

Understanding a failed approach is a useful result when it is tied to a
clear method and evidence boundary.

---

## Evidence & Navigation

The [portfolio evidence ledger](docs/EVIDENCE.md) consolidates claim-to-evidence
links and maturity levels across the repositories. It distinguishes local
tests and bounded experiments from deployment, production readiness, and
external validation.

- [Research index](docs/research-index.md) — questions, status, negative
  findings, and reproducibility conventions
- [Portfolio architecture](docs/portfolio-ecosystem.mmd) — conceptual
  relationships; not a runtime or data pipeline
- [Repository setup](docs/REPOSITORY-SETUP.md) — pending public repository
  metadata and approval-required settings
- [Architecture decision archive](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/architecture/02-decisions/README.md)
- [Engineering principles](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/docs/engineering-principles.md)

---

## Principles

- **Evidence over opinion** — Trace claims to observable results.
- **Explicit contracts over assumptions** — Make responsibilities and
  constraints visible.
- **Reliability over novelty** — Justify complexity through a real
  engineering need.
- **Failure analysis over happy-path testing** — Study what happens when
  assumptions stop holding.
- **Honest boundaries** — Separate implemented, tested, demonstrated,
  conceptual, and unverified work.

---

## Contact

- [GitHub](https://github.com/Hrithikesh-Computer)
- [Portfolio repository](https://github.com/Hrithikesh-Computer/Hrithikesh-Computer)
