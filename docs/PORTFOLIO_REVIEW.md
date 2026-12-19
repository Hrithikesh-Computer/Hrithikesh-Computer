# GitHub Portfolio Review and Improvement Plan

**Review date:** 2026-12-19  
**Account:** [Hrithikesh-Computer](https://github.com/Hrithikesh-Computer)  
**Purpose:** Keep the public portfolio accurate, discoverable, and evidence-led.

## Executive assessment

The portfolio has a coherent technical direction: agentic-system reliability, LLM infrastructure, evidence-led automation, and correctness engineering. Its strongest differentiator is the combination of bounded implementation work, explicit limitations, architecture decisions, and reproducible verification.

The main positioning gap is the difference between professional enterprise AI experience and the public reference projects. Keep that distinction explicit: private employer work is not represented as public code, and the public repositories are independent research/reference environments rather than one deployed runtime.

## Portfolio hierarchy

Recommended profile README and pinned repository order:

1. `production-agentic-ai` — agent authority, recovery, and reliability engineering.
2. `github-research-visibility` — evidence-led automation and human-reviewed publishing.
3. `llm-api-resilience` — provider-independent LLM API boundary proof of concept.
4. `median-two-sorted-arrays-polya` — algorithm contracts and differential validation.
5. `hard-problems-polya` — structured problem-solving methodology.

The profile README now follows this order and includes the canonical LinkedIn URL. Repository pinning and account-level profile settings still require a manual GitHub profile review.

## Public and private visibility

The latest account inventory contained 12 repositories: six public and six private. The public profile should feature only the public repositories and safe, approved descriptions. Keep private application repositories, private operational state, credentials, customer data, and employer-specific implementation details private. Do not make a repository public merely to increase the apparent project count.

## Verified default-branch workflow snapshot

Checked against GitHub Actions on 2026-12-19. Each result is scoped to the linked run and commit; a passing workflow proves only that its configured jobs passed.

| Repository | Inspected `main` commit | Workflow | Result at review time |
|---|---|---|---|
| `production-agentic-ai` | `8e8061cb26882b385413ecdbe740dc0c92c95b42` | [CI #50495043617](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/runs/50495043617) | In progress |
| `production-agentic-ai` | same | [Security #50495043605](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/runs/50495043605) · [Docs deploy #50495043711](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/runs/50495043711) | Both passed |
| `github-research-visibility` | `ecdf59c7ccc9f9265840050420bc977f8c7a642b` | [Python CI #50495149850](https://github.com/Hrithikesh-Computer/github-research-visibility/actions/runs/50495149850) | Passed |
| `llm-api-resilience` | `d0d4fea808abcd0f869175bbaf3236c7650edca5` | [Security #50495203475](https://github.com/Hrithikesh-Computer/llm-api-resilience/actions/runs/50495203475) | Passed |
| `hard-problems-polya` | `479f9044614d258f359adaba4d87e97b2f8e6025` | [Python Tests #50495095761](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/runs/50495095761) | In progress |
| `hard-problems-polya` | same | [Security #50495095769](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/runs/50495095769) · [CodeQL #50495095768](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/runs/50495095768) | Both passed |
| `median-two-sorted-arrays-polya` | `584a2b079a2c5b2f68bfd658c7d37ce0ec8f636f` | [Tests #50495249068](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/actions/runs/50495249068) | Passed |
| `median-two-sorted-arrays-polya` | same | [Security #50495249027](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/actions/runs/50495249027) | In progress |
| Profile repository | `d9573c2977be879ca6cb80ad3cdfd6b24722a9f4` | [CI #50494930191](https://github.com/Hrithikesh-Computer/Hrithikesh-Computer/actions/runs/50494930191) · [Security #50494930168](https://github.com/Hrithikesh-Computer/Hrithikesh-Computer/actions/runs/50494930168) | Both passed |

The snapshot includes the latest merged documentation updates. The Production Agentic AI reviewer walkthrough is still under review in [PR #19](https://github.com/Hrithikesh-Computer/production-agentic-ai/pull/19), so it is not described as a merged capability yet.

### Publication status — do not overstate

The successful explicit publish run [#50460389936](https://github.com/Hrithikesh-Computer/github-research-visibility/actions/runs/50460389936) predates the merge of the configuration-driven validation fix (commit `e14bedd88047b245f92fa6b8b0d45f14d6ed5307`). Therefore it does not verify the post-fix publication path. The post-fix CI and production-readiness PR gates passed, and scheduled draft generation passed. A fresh manual publish run remains a separate, owner-approved action because it can change public Pages content.

## Current pull-request state

A fresh scan of the five featured public repositories on 19 December 2026 found no open Dependabot pull requests. The previously listed dependency-update PRs have therefore been removed from this active-work list rather than carried forward as stale warnings.

One documentation change remains open: [Production Agentic AI PR #19](https://github.com/Hrithikesh-Computer/production-agentic-ai/pull/19), which adds a guided CRM evidence walkthrough. It is mergeable, but its CI was still running at the time of this review. No production behavior or model integration is claimed by that documentation change.

The profile changes in this review are already represented on the current profile `main` by the merged [PR #3](https://github.com/Hrithikesh-Computer/Hrithikesh-Computer/pull/3). The present branch is being rebased conceptually against that newer content and retains only the remaining setup-checklist consistency work.

## LinkedIn and professional positioning

The public LinkedIn profile reviewed on 19 December 2026 describes a focus on designing and building enterprise AI systems. Its visible experience/project content presents the Bob enterprise agentic-AI platform (April 2026–present) using LangGraph, Claude, Azure AI Search, OpenAI embeddings, Python/FastAPI, OpenTelemetry, Azure DevOps, and Docker. The profile itself reports 15 high-risk assessment processes and approximately 100 internal users. Treat these as profile-reported scope figures, not independently audited public portfolio metrics; do not repeat them in a case study or project README unless the employer disclosure approval permits it. The profile also lists the March 2025 Zinnia “Delivered Value” recognition. [LinkedIn profile](https://www.linkedin.com/in/nimje-ritikesh/)

The profile's recent visible activity discusses production context management: deciding what agents should retain, retrieve, compress, discard, or reconstruct, and how prompt caching changes compaction trade-offs. This is a useful bridge to the public repository work on state, response delivery, and evidence-led engineering. Prefer linking a concrete experiment or design note rather than repeating broad “production AI” claims. [Context-management post](https://www.linkedin.com/posts/nimje-ritikesh_how-should-production-agents-manage-growing-activity-7498597716541894656-P05U)

The portfolio and LinkedIn should tell the same story at different levels: enterprise GenAI work on LinkedIn, and bounded, inspectable public reference implementations on GitHub. The current GitHub README headline is `GenAI Developer · Agentic AI Systems · LLM Infrastructure · Systems Reliability`. A compatible LinkedIn headline is:

`GenAI Developer | Enterprise Agentic AI | LangGraph, RAG & LLM Infrastructure | Observability & Reliability`

Use outcome metrics only when they are approved for disclosure and traceable to a source. Useful categories include latency percentiles, workflow completion time, evaluation quality, retrieval quality, human-review rate, cost, and adoption. Do not publish employer/customer identifiers, proprietary prompts, internal diagrams, private data, or unsupported performance claims.

Technical posts should label mathematical examples as illustrative when they rely on independence assumptions. For example, multiplying four stage reliabilities of 0.95 assumes independent stages; it is not automatically a measured end-to-end system accuracy. The statement `P(Validation Fail | Generation Fail) = 0` should not be stated as a general property: independent deterministic checks can catch some generation errors, but they cannot guarantee correctness. Same-model self-checking should not be described as independent verification.

## Prioritized work plan

### P0 — Discoverability and accuracy
- [x] Add canonical LinkedIn URL to the profile README.
- [x] Add LinkedIn to the Contact section.
- [x] Refresh stale CI status claims and link them to specific runs.
- [x] Document the public/private visibility boundary.
- [ ] Manually pin the five featured repositories in the order above.
- [ ] Manually confirm GitHub account bio and website fields.

### P1 — Evidence quality and case study
- [x] Add a sanitized case-study template.
- [ ] Prepare one enterprise agentic-AI case study using only details approved for public disclosure.
- [ ] Add measured before/after outcomes only if independently supported and approved.
- [ ] Keep public reference-project evidence separate from employer work.

### P1 — Workflow verification
- [ ] After owner approval, dispatch the publication workflow on current main and inspect the deployed output.
- [ ] Re-check Dependabot PRs after rebase; merge only those with passing current checks.
- [ ] Verify the checkout v7 compatibility and security implications on current main.

### P2 — Representative non-production validation
Choose one integrated agentic workflow and validate it in a non-production environment with a real model provider, controlled tool execution, explicit human approval, state persistence, tracing, evaluation, failure injection, and a reproducible deployment path. This remains future work, not a current portfolio capability.

## Manual GitHub account actions

Repository file changes do not update account-level settings. After this PR is reviewed:

1. Open [GitHub profile](https://github.com/Hrithikesh-Computer).
2. Pin the five repositories in the hierarchy above.
3. Set the profile bio to: `GenAI Developer | Agentic AI Systems | LLM Infrastructure | Systems Reliability`.
4. Set the website field to [my-portfolio-a9ec7.web.app](https://my-portfolio-a9ec7.web.app).

## Acceptance criteria

- The first screen communicates current professional direction and links to LinkedIn and the portfolio.
- The three strongest engineering projects are discoverable within one click.
- Each project landing page explains what can be run, what evidence exists, and what is not implemented.
- CI claims link to dated workflow runs and are not conflated with production validation.
- No private state, credentials, generated unapproved article, or unsupported production claim is exposed.
