# Ritikesh Nimje

![Investigating Systems. Engineering Answers.](assets/portfolio-social-preview.png)

**GenAI Developer | Agentic AI Systems | LLM Infrastructure | Systems Reliability**

I build GenAI applications and investigate the engineering systems around them: agent workflows, tool and authority boundaries, model-provider interfaces, observability, recovery, and reliability. My public work combines bounded implementations, engineering research, reproducible checks, and explicit evidence about what is—and is not—validated.

[Portfolio website](https://my-portfolio-a9ec7.web.app) ·
[GitHub](https://github.com/Hrithikesh-Computer) ·
[LinkedIn](https://www.linkedin.com/in/nimje-ritikesh/) ·
[X](https://x.com/NimjeRitikesh) ·
[Research index](docs/research-index.md) ·
[Portfolio evidence ledger](docs/EVIDENCE.md)

## Start here

| Explore | What you will find |
|---|---|
| [Interactive CRM approval simulator](https://hrithikesh-computer.github.io/production-agentic-ai/) | Five synthetic scenarios covering approval, rejection, revoked authority, stale records, and audit-store recovery. |
| [Agentic AI engineering showcase](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/docs/SHOWCASE.md) | Walkthroughs, implementation links, tests, contracts, and evidence boundaries. |
| [GitHub Research Visibility guide](https://github.com/Hrithikesh-Computer/github-research-visibility/blob/main/docs/END_TO_END_USER_GUIDE.md) | How repository evidence becomes reviewed, source-linked portfolio and article drafts. |

*The simulator is a browser-only demonstration using synthetic data; it does not connect to a live CRM.*

---

## Engineering focus

- **Agentic AI systems** — Orchestration, authority, human approval, state transitions, tool boundaries, recovery, and evaluation.
- **LLM infrastructure** — Provider interfaces, capability policies, transport boundaries, request/response contracts, and failure handling.
- **Production reliability** — Observability, bounded resources, reproducibility, fault injection, and operational evidence.
- **Correctness engineering** — Invariants, algorithm contracts, differential testing, and proof-oriented problem solving.

The projects below are independent repositories and reference environments. They do not share a deployed runtime, and local tests or synthetic experiments are not presented as production validation.

---

## Professional experience

I currently work as a GenAI Developer at 9NEXUS, building enterprise GenAI capabilities across agent workflows, retrieval, context management, backend services, and observability. Previously, I worked on backend and integration systems at Zinnia in life-insurance and financial-services technology.

This professional work is distinct from the public reference repositories below. The repositories contain independently reviewable research and demonstrations, not employer code or a deployed copy of those systems.

---

## Selected engineering work

### 1. Agentic AI reliability research

[**production-agentic-ai**](https://github.com/Hrithikesh-Computer/production-agentic-ai)

An engineering research workspace for agent authority, approval boundaries, response delivery, streaming, recovery, and failure semantics. It includes bounded Python reference implementations, local CRM approval/audit simulations, synthetic experiments, tests, and architecture decision records.

**Try:** [Interactive CRM approval simulator](https://hrithikesh-computer.github.io/production-agentic-ai/) (synthetic, browser-only scenarios)

**Explore:** [Showcase](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/docs/SHOWCASE.md) · [Reading guide](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/docs/reading-guide.md) · [Architecture decisions](https://github.com/Hrithikesh-Computer/production-agentic-ai/tree/main/architecture/02-decisions) · [Evidence](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/docs/EVIDENCE.md)

**Boundary:** These are separate local evidence slices, not a deployed end-to-end agent, live CRM integration, live model integration, or customer-outcome study.

### 2. GitHub Research Visibility

[**github-research-visibility**](https://github.com/Hrithikesh-Computer/github-research-visibility)

An evidence-led engineering intelligence and publishing system. It ingests configured public GitHub activity, creates source-linked engineering records, builds a cross-repository knowledge layer, and prepares portfolio, article, and media drafts for human review.

**Explore:** [End-to-end operating guide](https://github.com/Hrithikesh-Computer/github-research-visibility/blob/main/docs/END_TO_END_USER_GUIDE.md) · [Where to review generated articles](https://github.com/Hrithikesh-Computer/github-research-visibility/blob/main/docs/END_TO_END_USER_GUIDE.md#where-to-review-the-generated-articles) · [Content authoring workflow](https://github.com/Hrithikesh-Computer/github-research-visibility/blob/main/docs/content-author-context-workflow.md)

**Boundary:** Generated content remains review-only until exact-revision human approval. Public publishing is a separate, explicitly dispatched workflow; private operational state is kept in a separate private repository.

### 3. LLM API resilience

[**llm-api-resilience**](https://github.com/Hrithikesh-Computer/llm-api-resilience)

A proof of concept for isolating application code from provider-specific request and response formats through canonical interfaces, capability policies, bounded HTTPS transport, normalized failures, and deterministic offline contract tests.

**Explore:** [Architecture](https://github.com/Hrithikesh-Computer/llm-api-resilience/blob/main/docs/architecture.mmd) · [Decision records](https://github.com/Hrithikesh-Computer/llm-api-resilience/tree/main/docs/adr) · [Evidence](https://github.com/Hrithikesh-Computer/llm-api-resilience/blob/main/docs/EVIDENCE.md)

**Boundary:** Offline adapter tests do not establish live provider compatibility, model quality, automatic retries, fallback behavior, or production reliability.

### 4. Correctness and problem-solving research

- [**median-two-sorted-arrays-polya**](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya) — Contract-specific median and order-statistic variants, differential testing, and explicit input semantics.
- [**hard-problems-polya**](https://github.com/Hrithikesh-Computer/hard-problems-polya) — A structured problem-solving workflow using simpler references, invariants, correctness arguments, differential tests, and independent re-solving.

---

## How I work

1. **Frame the problem** — Identify the actual requirement, assumptions, constraints, and failure conditions.
2. **Map the system** — Make interfaces, state, trust boundaries, and responsibilities explicit.
3. **Build a bounded reference** — Implement the smallest useful artifact that can test a specific claim.
4. **Verify behavior** — Use deterministic tests, negative cases, differential checks, fault injection, or reproducible experiments.
5. **Publish with evidence** — Link claims to code and results; label conceptual, synthetic, local, and externally validated work accurately.

## Evidence and engineering standards

I prefer explicit contracts over implicit assumptions, failure analysis over happy-path-only testing, and evidence over unsupported claims.

- [Research index](docs/research-index.md) — investigations, status, negative findings, and open questions.
- [Portfolio evidence ledger](docs/EVIDENCE.md) — claim-to-evidence links and verification provenance.
- [Portfolio ecosystem diagram](docs/portfolio-ecosystem.mmd) — conceptual relationships, not a shared runtime.
- [Portfolio review and improvement plan](docs/PORTFOLIO_REVIEW.md) — current gaps, verified CI snapshot, and follow-up work.
- [Sanitized case-study template](docs/CASE_STUDY_TEMPLATE.md) — structure for a publishable case study without confidential details.
- [Repository setup checklist](docs/REPOSITORY-SETUP.md) — metadata and account-level settings that require manual review.

## Contact

- [LinkedIn](https://www.linkedin.com/in/nimje-ritikesh/)
- [X](https://x.com/NimjeRitikesh)
- [Portfolio website](https://my-portfolio-a9ec7.web.app)
- [GitHub](https://github.com/Hrithikesh-Computer)


## GitHub profile and repository metadata

**Canonical positioning:** GenAI Developer | Agentic AI Systems | LLM Infrastructure | Systems Reliability.

I build enterprise GenAI capabilities and investigate orchestration, grounded retrieval, context and tool boundaries, observability, recovery, and reliability. Public repositories are independent research and reference projects, not employer code or one deployed platform.

### Recommended five pinned repositories

1. [production-agentic-ai](https://github.com/Hrithikesh-Computer/production-agentic-ai) — agent authority, approval, recovery, and reliability.
2. [github-research-visibility](https://github.com/Hrithikesh-Computer/github-research-visibility) — evidence-led engineering intelligence and publishing automation.
3. [llm-api-resilience](https://github.com/Hrithikesh-Computer/llm-api-resilience) — canonical LLM interfaces and bounded provider adapters.
4. [median-two-sorted-arrays-polya](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya) — contract-focused algorithm correctness.
5. [hard-problems-polya](https://github.com/Hrithikesh-Computer/hard-problems-polya) — broader Pólya-based problem-solving practice.

### Account settings to verify

- Suggested bio: `GenAI Developer building agentic AI systems; researching LLM infrastructure, reliability, and correctness.`
- Website: [portfolio](https://my-portfolio-a9ec7.web.app/).
- Social profiles: [LinkedIn](https://www.linkedin.com/in/nimje-ritikesh/) · [X](https://x.com/NimjeRitikesh).
- Suggested repository topics and descriptions are maintained in [the profile setup guide](docs/REPOSITORY-SETUP.md).

Repository pins, account bio, website and social fields are account-level GitHub settings; this README does not claim they have been changed.
