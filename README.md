# Ritikesh Nimje

![Investigating Systems. Engineering Answers.](assets/portfolio-social-preview.png)

**Production AI Systems Engineer**  
*Designing reliable, observable and controllable AI systems.*

I build and study the systems around AI models: agent workflows, provider boundaries, retrieval, observability, evaluation, and recovery. My focus is practical systems engineering—explicit authority, bounded behavior, inspectable failures, and evidence that makes technical claims easier to verify.

**Technical pillars**

1. **Agentic systems and orchestration** — Workflow design, tool execution, authority boundaries, human approval, state management, and recovery.
2. **LLM infrastructure and provider abstraction** — Canonical interfaces, capability policies, transport boundaries, request/response contracts, and provider failure handling.
3. **Reliability, observability and evaluation** — Tracing, bounded resources, fault injection, reproducible tests, evaluation methodology, and operational evidence.
4. **Research intelligence and engineering automation** — Source-linked engineering knowledge, cross-project intelligence, evidence curation, and human-reviewed automation.

Correctness engineering—contracts, invariants, differential testing, and proof-oriented problem solving—supports all four pillars.

[Portfolio website](https://my-portfolio-a9ec7.web.app) ·
[GitHub profile](https://github.com/Hrithikesh-Computer) ·
[Profile repository](https://github.com/Hrithikesh-Computer/Hrithikesh-Computer) ·
[LinkedIn](https://www.linkedin.com/in/nimje-ritikesh/) ·
[X](https://x.com/NimjeRitikesh) ·
[Research index](docs/research-index.md) ·
[Portfolio evidence ledger](docs/EVIDENCE.md)


## Explore the live applications

| Application | What to try | Important boundary |
|---|---|---|
| [**Possibility Explorer**](https://possibility-explorer.streamlit.app/) | Map a decision into distinct paths, trade-offs, assumptions, and questions worth testing. | Sign-in required. A structured thinking aid—not an exhaustive search, fact-checker, or decision-maker. |
| [**LLM Provider Resilience Lab**](https://llm-provider-resilience-lab.streamlit.app/) | Send one live request through the Groq adapter or run deterministic offline timeout, HTTP 503, and recovery scenarios. | A single live response is not a provider reliability benchmark. Offline scenarios do not call a provider. |
| [**Research Intelligence Workspace**](https://research-intelligence-lab.streamlit.app/) | Explore a selected collection through explainable lexical search, topic signals, provenance, and quality diagnostics. | Findings are limited to the selected dataset; sparse coverage does not prove novelty. The hosted URL currently needs its Streamlit public-access setting or deployment restored; see the [deployment recovery guide](https://github.com/Hrithikesh-Computer/research-intelligence#streamlit-community-cloud-deployment). |
| [**Agentic AI Authority Simulator**](https://agentic-ai-simulator.streamlit.app/) | Walk through proposal, independent review, execution-time authority checks, and conditional writes. | Browser-only synthetic CRM data; no live CRM, identity provider, database, or LLM connection. |

**Suggested path:** start with the LLM lab for a public offline simulation. After signing in, use Possibility Explorer for decision framing, then explore the Research Intelligence workspace and agent-authority simulator for evidence and control patterns.

Deployment notes: [Streamlit Community Cloud deployment guide](docs/STREAMLIT_DEPLOYMENT.md).


## Start here

| Explore | What you will find |
|---|---|
| [Interactive CRM approval simulator](https://hrithikesh-computer.github.io/github-research-visibility/production-agentic-ai/) | Five synthetic scenarios covering approval, rejection, revoked authority, stale records, and audit-store recovery. |
| [Agentic AI engineering showcase](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/docs/SHOWCASE.md) | Walkthroughs, implementation links, tests, contracts, and evidence boundaries. |
| [GitHub Research Visibility guide](https://github.com/Hrithikesh-Computer/github-research-visibility/blob/main/docs/END_TO_END_USER_GUIDE.md) | How repository evidence becomes reviewed, source-linked portfolio and article drafts. |

*The simulator is a browser-only demonstration using synthetic data; it does not connect to a live CRM.*

---

## Engineering approach

I organize my work around four connected technical pillars: agentic systems and orchestration; LLM infrastructure and provider abstraction; reliability, observability and evaluation; and research intelligence and engineering automation.

Across these areas, I prioritize explicit contracts, bounded behavior, testable failure modes, reproducible evidence, and clear operational boundaries. Correctness engineering—especially invariants, differential testing, and proof-oriented problem solving—underpins the work.

The projects below are independent repositories and reference environments. They do not share a deployed runtime, and local tests or synthetic experiments are not presented as production validation.

---

## Professional experience

I currently work as a GenAI Developer at 9NEXUS, building enterprise GenAI capabilities across agent workflows, retrieval, context management, backend services, and observability. Previously, I worked on backend and integration systems at Zinnia in life-insurance and financial-services technology.

This professional work is distinct from the public reference repositories below. The repositories contain independently reviewable research and demonstrations, not employer code or a deployed copy of those systems.

---

## Four-pillar technical portfolio

See the [four-pillar case-study index](docs/FOUR_PILLAR_PORTFOLIO.md) for the engineering questions, implementation evidence, evaluation links, and limitations behind each pillar.

## Selected engineering work

### 1. Agentic AI reliability research

[**production-agentic-ai**](https://github.com/Hrithikesh-Computer/production-agentic-ai)

An engineering research workspace for agent authority, approval boundaries, response delivery, streaming, recovery, and failure semantics. It includes bounded Python reference implementations, local CRM approval/audit simulations, synthetic experiments, tests, and architecture decision records.

**Try:** [Interactive CRM approval simulator](https://hrithikesh-computer.github.io/github-research-visibility/production-agentic-ai/) (synthetic, browser-only scenarios)

**Explore:** [Showcase](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/docs/SHOWCASE.md) · [Reading guide](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/docs/reading-guide.md) · [Architecture decisions](https://github.com/Hrithikesh-Computer/production-agentic-ai/tree/main/architecture/02-decisions) · [Evidence](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/docs/EVIDENCE.md)

**Boundary:** These are separate local evidence slices, not a deployed end-to-end agent, live CRM integration, live model integration, or customer-outcome study.

### 2. LLM infrastructure and provider abstraction

[**llm-api-resilience**](https://github.com/Hrithikesh-Computer/llm-api-resilience)

A proof of concept for isolating application code from provider-specific request and response formats through canonical interfaces, capability policies, bounded HTTPS transport, normalized failures, and deterministic offline contract tests.

**Explore:** [Architecture](https://github.com/Hrithikesh-Computer/llm-api-resilience/blob/main/docs/architecture.mmd) · [Decision records](https://github.com/Hrithikesh-Computer/llm-api-resilience/tree/main/docs/adr) · [Evidence](https://github.com/Hrithikesh-Computer/llm-api-resilience/blob/main/docs/EVIDENCE.md)

**Boundary:** Offline adapter tests do not establish live provider compatibility, model quality, automatic retries, fallback behavior, or production reliability.

### 3. Research intelligence and engineering automation

[**github-research-visibility**](https://github.com/Hrithikesh-Computer/github-research-visibility)

An evidence-led engineering intelligence and publishing system. It ingests configured public GitHub activity, creates source-linked engineering records, builds a cross-repository knowledge layer, and prepares portfolio, article, and media drafts for human review.

**Explore:** [End-to-end operating guide](https://github.com/Hrithikesh-Computer/github-research-visibility/blob/main/docs/END_TO_END_USER_GUIDE.md) · [Where to review generated articles](https://github.com/Hrithikesh-Computer/github-research-visibility/blob/main/docs/END_TO_END_USER_GUIDE.md#where-to-review-the-generated-articles) · [Content authoring workflow](https://github.com/Hrithikesh-Computer/github-research-visibility/blob/main/docs/content-author-context-workflow.md)

**Boundary:** Generated content remains review-only until exact-revision human approval. Public publishing is a separate, explicitly dispatched workflow; private operational state is kept in a separate private repository.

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

- [Four-pillar portfolio and technical case studies](docs/FOUR_PILLAR_PORTFOLIO.md) — evidence-linked map of the four engineering pillars and their implementation boundaries.

I prefer explicit contracts over implicit assumptions, failure analysis over happy-path-only testing, and evidence over unsupported claims.

- [Research index](docs/research-index.md) — investigations, status, negative findings, and open questions.
- [Portfolio evidence ledger](docs/EVIDENCE.md) — claim-to-evidence links and verification provenance.
- [Portfolio ecosystem diagram](docs/portfolio-ecosystem.mmd) — conceptual relationships, not a shared runtime.
- [Portfolio review and improvement plan](docs/PORTFOLIO_REVIEW.md) — current gaps, verified CI snapshot, and follow-up work.
- [Sanitized case-study template](docs/CASE_STUDY_TEMPLATE.md) — structure for a publishable case study without confidential details.
- [Repository setup checklist](docs/REPOSITORY-SETUP.md) — metadata and account-level settings that require manual review.


## Explore the engineering portfolio

- **[Live portfolio](https://my-portfolio-a9ec7.web.app/)** — professional experience, selected work, skills, and connected public research.
- **[GitHub Pages showcase](https://hrithikesh-computer.github.io/github-research-visibility/)** — static project index, research connections, and reviewed technical writing.
- **[Public repositories](https://github.com/Hrithikesh-Computer?tab=repositories)** — inspect source, tests, decisions, and evidence at each canonical project.
- **[Research index](docs/research-index.md)** · **[Evidence ledger](docs/EVIDENCE.md)** · **[Portfolio review](docs/PORTFOLIO_REVIEW.md)**

The portfolio surfaces are complementary: the website is the professional overview, this README is the GitHub entry point, and each project repository remains authoritative for its implementation and evidence. Private repositories and operational state are not part of the public showcase.

## Contact

- [LinkedIn](https://www.linkedin.com/in/nimje-ritikesh/)
- [X](https://x.com/NimjeRitikesh)
- [Portfolio website](https://my-portfolio-a9ec7.web.app)
- [GitHub](https://github.com/Hrithikesh-Computer)

## Research and project map

The repositories form a connected research portfolio, not a single deployed platform. Each project retains its own source code, tests, decisions, and evidence ledger; the links below describe documented intellectual and workflow relationships only.

| Portfolio layer | Canonical project | Role in the ecosystem |
|---|---|---|
| Research foundations | [research-prerequisites](https://github.com/Hrithikesh-Computer/research-prerequisites) | Domain-agnostic methods, ethics, reproducibility, and research practice used across investigations. |
| Agentic systems | [production-agentic-ai](https://github.com/Hrithikesh-Computer/production-agentic-ai) | Agent authority, approvals, state, response delivery, recovery, and reliability research. |
| LLM infrastructure | [llm-api-resilience](https://github.com/Hrithikesh-Computer/llm-api-resilience) | Provider boundary, capability policy, transport contracts, and offline adapter verification. |
| Problem-solving method | [hard-problems-polya](https://github.com/Hrithikesh-Computer/hard-problems-polya) | General Pólya-inspired problem-solving workflow and evidence discipline. |
| Focused correctness study | [median-two-sorted-arrays-polya](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya) | Detailed median/order-statistic study connected to the broader problem-solving method. |
| Evidence and knowledge layer | [github-research-visibility](https://github.com/Hrithikesh-Computer/github-research-visibility) | Curates public repository activity into source-linked engineering records and human-reviewed content drafts. |

**How the connections work:** research-prerequisites supplies research practice; the engineering and algorithm repositories remain independent sources of implementation evidence; GitHub Research Visibility maps approved public evidence across projects; this profile and the portfolio website present reviewed summaries. No shared runtime or automatic claim of production readiness is implied.

For the maintained project catalog, relationship graph, data ownership, and five-phase integration contract, see the [ecosystem integration guide](https://github.com/Hrithikesh-Computer/github-research-visibility/blob/main/docs/ECOSYSTEM_INTEGRATION.md).
