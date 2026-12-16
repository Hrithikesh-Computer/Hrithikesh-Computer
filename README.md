# Ritikesh Nimje

![Investigating Systems. Engineering Answers.](assets/portfolio-social-preview.png)

### Investigating Systems. Engineering Answers.
**Independent Researcher · Systems Engineering · Applied AI**

I am interested in understanding how complex systems work, why they fail,
and how they can be made more reliable.

My work explores problems across software engineering, distributed systems,
algorithms, and applied AI. I approach engineering as an investigative
process: question assumptions, study the constraints, compare alternatives,
build reference implementations, test failure cases, and document what the
evidence supports.

I don't just build things. I investigate the ideas, assumptions, and
engineering decisions behind them.

[Explore the research index](docs/research-index.md) for notes, experiments,
decision records, and the evidence boundaries behind this work.

---

## Research Interests

| Area | Questions I Investigate |
|---|---|
| **Agentic AI Systems** | How should agents coordinate, delegate, recover, and remain within defined authority? |
| **Context & Memory Engineering** | What should an intelligent system retain, retrieve, update, or discard? |
| **LLM Infrastructure** | How can applications remain reliable across changing providers, capabilities, and interfaces? |
| **Systems Architecture** | How do boundaries, contracts, and state transitions influence system behavior? |
| **Algorithms & Correctness** | Under which assumptions does an algorithm work, and how can correctness be established? |
| **Reliability & Evaluation** | How can we distinguish apparent success from demonstrated reliable behavior? |

---

## Selected Research & Engineering Work

### 01 · Agentic AI Systems
[**production-agentic-ai**](https://github.com/Hrithikesh-Computer/production-agentic-ai)

Research handbook and bounded reference implementations for agent authority,
approval workflows, context boundaries, recovery, observability, and
system reliability.

[Repository](https://github.com/Hrithikesh-Computer/production-agentic-ai) · [Evidence](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/docs/EVIDENCE.md)

### 02 · LLM Infrastructure & Resilience
[**llm-api-resilience**](https://github.com/Hrithikesh-Computer/llm-api-resilience)

A proof of concept for isolating application code from provider-specific
formats and changing LLM capabilities.

Investigations include provider abstraction, capability negotiation,
transport boundaries, normalized errors, offline testing, and resilience.

[Repository](https://github.com/Hrithikesh-Computer/llm-api-resilience) · [Decision records](https://github.com/Hrithikesh-Computer/llm-api-resilience/tree/docs/llm-readme/docs/adr)

### 03 · Mathematical Problem Solving
[**hard-problems-polya**](https://github.com/Hrithikesh-Computer/hard-problems-polya)

An evidence-driven problem-solving environment inspired by George Pólya's
*How to Solve It*. The objective is to understand the problem, establish
correctness, and independently verify the solution.

[Repository](https://github.com/Hrithikesh-Computer/hard-problems-polya) · [Evidence](https://github.com/Hrithikesh-Computer/hard-problems-polya/blob/main/docs/EVIDENCE.md)

### 04 · Algorithmic Correctness
[**median-two-sorted-arrays-polya**](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya)

An investigation into median and order-statistic algorithms under different
input contracts and assumptions, including partition-based selection,
reference implementations, differential testing, and correctness boundaries.

[Repository](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya) · [Evidence](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/blob/main/docs/EVIDENCE.md)

---

## How I Investigate Problems

1. **Question** — Identify the actual problem and challenge existing assumptions.
2. **Understand** — Study the domain, constraints, prior approaches, and failure conditions.
3. **Hypothesize** — Explain observed behavior or propose an alternative approach.
4. **Experiment** — Build small implementations, compare alternatives, and test edge cases.
5. **Verify** — Use proofs, tests, references, and reproducible evidence where appropriate.
6. **Document** — Publish findings, limitations, unresolved questions, and lessons learned.

Not every investigation produces a successful implementation. Understanding
why an approach fails is also a useful result.

The [research index](docs/research-index.md) tracks investigation status,
negative findings, decision records, and a reproducibility checklist.

## Engineering Principles

- **Evidence over opinion** — Claims should be traceable to observable results.
- **Understanding over imitation** — Reproducing an approach is not understanding it.
- **Explicit contracts over assumptions** — Make responsibilities and constraints visible.
- **Reliability over novelty** — A new approach should justify its complexity.
- **Failure analysis over happy-path testing** — Study what happens when assumptions stop holding.
- **Intellectual honesty over impressive claims** — Separate implemented, tested, demonstrated, and unverified work.

## Architecture of the Portfolio

These repositories are independent projects, not one integrated runtime. The
[portfolio diagram](docs/portfolio-ecosystem.mmd) describes a conceptual
narrative from problem-solving practice through contract study to reliability
research; it does not represent runtime dependencies or a deployed data
pipeline.

The [portfolio evidence ledger](docs/EVIDENCE.md) maps public claims to
evidence and explicitly records their maturity and limits.

---

## Beyond Computer Science

My curiosity also extends to philosophy, mathematics, systems thinking,
and science. Ideas from one discipline often provide useful perspectives
on problems in another.

## Research Philosophy

> Don't stop at making something work. Understand why it works, discover where it breaks, and establish what the evidence actually proves.

**Curiosity starts the investigation. Evidence shapes the conclusion. Engineering makes the idea tangible.**
