# Hrithikesh-Computer

I turn explicit contracts and independent reasoning into verifiable AI
boundaries and carefully bounded agent-system designs. I make the evidence,
failure modes, and limits visible rather than treating maturity or
production readiness as an adjective.

The four repositories are independent projects, not an integrated or deployed
platform. Recruiters can inspect recent scope; hiring managers can follow
architecture and judgment; security reviewers can trace controls to tests and
documented gaps.

## Start here

| Reader | 30-second / 5-minute / 10-minute path |
|---|---|
| Recruiter | [Featured projects](#featured-projects) -> [evidence ledger](docs/EVIDENCE.md) -> latest repository activity |
| Hiring manager / staff engineer | [Architecture](#architecture-of-the-portfolio) -> project [principles](#how-i-build-ai-systems) -> named ADR and implementation evidence |
| Security reviewer | [Security and reliability scorecard](#security-and-reliability-scorecard) -> each repository threat model -> attack tests and CI |

## Featured projects

Maturity is scope-specific: **L1** is local tests or deterministic evaluation;
**L2** is repeatable bounded evidence for named slices. No L3 or operational
deployment claim is made.

| Project | Problem | Skill demonstrated | Maturity | Evidence | Last verified |
|---|---|---|---|---|---|
| [hard-problems-polya](https://github.com/Hrithikesh-Computer/hard-problems-polya) | Difficult algorithm practice with independently verifiable progress | Pólya reasoning, references, proofs, stress tests | L1 | [ledger](https://github.com/Hrithikesh-Computer/hard-problems-polya/blob/main/docs/EVIDENCE.md) | 2026-12-16 |
| [median-two-sorted-arrays-polya](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya) | Median and order-statistic variants with distinct contracts | Input contracts, invariants, complexity, differential tests | L1 | [ledger](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/blob/main/docs/EVIDENCE.md) | 2026-12-16 |
| [llm-api-resilience](https://github.com/Hrithikesh-Computer/llm-api-resilience) | Public vendor-boundary proof of concept | Canonical types, capability gates, transport boundaries | L1 | [Public repository](https://github.com/Hrithikesh-Computer/llm-api-resilience) | 2026-12-16 local |
| [production-agentic-ai](https://github.com/Hrithikesh-Computer/production-agentic-ai) | Agent architecture and bounded reliability research | Authority, approval, audit, protocol and recovery tests | L2 | [ledger](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/docs/EVIDENCE.md) | 2026-12-16 |

The LLM repository is public, but its live branch has no evidence ledger and
none of the new local evidence has been pushed or remotely verified. It is
reported as public-source/local-evidence rather than remote-CI proof.

## Architecture of the portfolio

This is a learning narrative, not a runtime pipeline or deployed service.

```mermaid
flowchart LR
    reasoning["Pólya problem-solving method<br/>hard-problems-polya"]
    contracts["Contract-focused algorithm study<br/>median-two-sorted-arrays-polya"]
    reliability["LLM API boundary proof of concept<br/>llm-api-resilience<br/>public repository"]
    agents["Agent-system reliability research<br/>production-agentic-ai"]
    reasoning -.->|"reasoning and verification"| contracts
    contracts -.->|"explicit contracts"| reliability
    reliability -.->|"reliability questions"| agents
    note["Conceptual portfolio narrative only.<br/>Four independent repositories;<br/>no integrated runtime or data pipeline."]
    contracts -.-> note
```

Source: [docs/portfolio-ecosystem.mmd](docs/portfolio-ecosystem.mmd).
Draft social artwork: [PNG preview](assets/portfolio-social-preview.png) |
[editable SVG](assets/portfolio-social-preview.svg).

## How I build AI systems

1. **Define the contract first.** [Hard-problem solved status](https://github.com/Hrithikesh-Computer/hard-problems-polya/blob/main/docs/engineering-principles.md) and [median contract principles](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/blob/main/docs/engineering-principles.md) make assumptions visible.
2. **Keep vendor and model boundaries explicit.** The [public LLM POC](https://github.com/Hrithikesh-Computer/llm-api-resilience) uses a canonical client and provider adapter.
3. **Treat model and tool output as untrusted.** [The agent threat model](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/docs/threat-model.md) separates proposals from authority and human approval.
4. **Measure locally, then state the limit.** The LLM POC's local eval runner and the [CRM contract eval](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/docs/evaluations.md) distinguish bounded evidence from production outcomes.
5. **Escalate and fail closed instead of guessing.** The local LLM reliability notes and [agent failure behavior](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/docs/threat-model.md) document what is absent and what happens next.

## Security and reliability scorecard

The scorecard is pulled from checked-in evidence and automation; local results
are labeled rather than converted into remote-CI proof.

| Area | Evidence-backed status |
|---|---|
| Tests | Hard problems: 203 passed, 82.69% coverage; median: 71 passed; LLM POC: 44 passed locally; production: 311 passed, 8 xfailed, 90.17% coverage |
| Lint and types | Ruff and mypy are passed locally where configured |
| Dependency audit | Hard problems, median, LLM POC, and production report no known audit findings in the latest local runs |
| Security automation | Gitleaks, CodeQL, Dependabot, and SBOM workflows are configured; remote run results are not yet verified |
| Agent authority | Local approval/authority/recovery slices are L2; no live identity, CRM, model, or production deployment is claimed |
| LLM boundary | 44 local tests cover mapping, malformed output, tool-field tampering, 1 MiB limits, and secret-log probes |

See the [combined evidence ledger](docs/EVIDENCE.md) for the claim/status
snapshot and verification dates.

## Portfolio repository health

[![Portfolio repository health](https://github.com/Hrithikesh-Computer/Hrithikesh-Computer/actions/workflows/repository-health.yml/badge.svg?branch=main)](https://github.com/Hrithikesh-Computer/Hrithikesh-Computer/actions/workflows/repository-health.yml)

A weekly check covers this profile and all four featured repositories. The
overall result is healthy only when every repository has passing CI on its
current default-branch commit and a passing security run from the last 14 days.
Missing or stale checks show as `UNKNOWN` and do not count as healthy. See the
[workflow runs and detailed reports](https://github.com/Hrithikesh-Computer/Hrithikesh-Computer/actions/workflows/repository-health.yml).

## Currently working on

- Publishing the latest local evidence and workflow changes for
  `llm-api-resilience`, then externally verifying a provider-boundary contract
- Reaching a bounded non-production agent validation with real identity,
  conditional CRM writes, durable audit, rollback, and telemetry:
  [agent roadmap](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/ROADMAP.md)
- Keeping each evidence ledger and security workflow current:
  [combined evidence ledger](docs/EVIDENCE.md)

## Contact

Use [GitHub](https://github.com/Hrithikesh-Computer) for repository discussions
and issue reports. I am interested in roles and collaborations involving
reliable AI systems, LLM infrastructure, security boundaries, and agent-system
engineering. No customer or production experience is claimed by this portfolio.
