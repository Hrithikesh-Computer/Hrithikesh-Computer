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

Refreshed against GitHub Actions on 2026-12-19. The table records the latest observed successful main-branch workflow runs at review time. A passing workflow proves only that its configured jobs passed; it does not establish production validation.

| Repository | Main commit | Workflow result |
|---|---|---|
| `production-agentic-ai` | `db119db2` | [CI passed](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/runs/50499997102) · [Security passed](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/runs/50499997104) |
| `github-research-visibility` | `9dd991ab` | [Python CI passed](https://github.com/Hrithikesh-Computer/github-research-visibility/actions/runs/50499899971) |
| `llm-api-resilience` | `73a28915` | [Security passed](https://github.com/Hrithikesh-Computer/llm-api-resilience/actions/runs/50499982515) |
| `median-two-sorted-arrays-polya` | `584a2b07` | [Tests passed](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/actions/runs/50495249068) · [Security passed](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/actions/runs/50495249027) |
| `hard-problems-polya` | `d5dc4d0d` | [Python Tests passed](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/runs/50509547123) · [Security passed](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/runs/50509547071) · [CodeQL passed](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/runs/50509547206) |
| Profile repository | `f93c6e90` | [CI passed](https://github.com/Hrithikesh-Computer/Hrithikesh-Computer/actions/runs/50510264431) · [Security passed](https://github.com/Hrithikesh-Computer/Hrithikesh-Computer/actions/runs/50510264372) |
| Portfolio frontend | `004cb5eb` | [Firebase Hosting deployment passed](https://github.com/Hrithikesh-Computer/my-portfolio-website/actions/runs/50509712395) |
| Portfolio contact backend | `54082d3f` | [Validation workflow passed](https://github.com/Hrithikesh-Computer/my-portfolio-website-backend/actions/runs/50485574716) |

These are repository-specific workflow results. They do not verify live Firestore rules, contact-form delivery, rate limiting, account-level profile settings, or social-platform profile content.

### Publication status — do not overstate

The current living-portfolio draft workflow on `main` passed at commit `e14bedd8` ([run #50488256212](https://github.com/Hrithikesh-Computer/github-research-visibility/actions/runs/50488256212)). Draft generation is not publication. A fresh public Pages publication remains a separate owner-approved action because it changes public content; do not infer that it has run from CI or draft-generation success.

## Firebase security remediation — pull request opened

- [Portfolio frontend PR #4](https://github.com/Hrithikesh-Computer/my-portfolio-website/pull/4) proposes default-deny Firestore rules with public reads only under `portfolio_apps/{appId}/**`, disables unauthenticated browser-side blog creation, and configures `firebase.json` to include the rules file.
- The PR is open and its Firebase Hosting preview workflow was queued at the time of this review. It has **not** been merged or deployed.
- The rule scope must be checked against the deployed Firestore data model before merge. Admin SDK writes bypass Firestore client rules; this change does not affect server-side Admin SDK operations.
- After merge, deploy rules separately and test both public reads and denied anonymous writes. Do not claim Firebase is fully secured until those deployed checks pass.
- The contact endpoint still has no shared rate limiter. A durable rate limiter requires a reviewed storage/edge design; an in-memory counter would not be sufficient across function instances.

## Current pull-request state

Refreshed on 19 December 2026:

- [Production Agentic AI PR #19](https://github.com/Hrithikesh-Computer/production-agentic-ai/pull/19) is merged. The merge commit is `d011a786`; the documentation deployment succeeded ([run #50496865417](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/runs/50496865417)). Subsequent CI and security checks on `main` also passed.
- No open pull requests were found in `production-agentic-ai`, `github-research-visibility`, `llm-api-resilience`, or `median-two-sorted-arrays-polya`.
- Three Dependabot pull requests remain open in `hard-problems-polya`: [#18](https://github.com/Hrithikesh-Computer/hard-problems-polya/pull/18), [#17](https://github.com/Hrithikesh-Computer/hard-problems-polya/pull/17), and [#13](https://github.com/Hrithikesh-Computer/hard-problems-polya/pull/13). They require individual diff, compatibility, and CI review before merging.
- The profile README and its profile-review documentation are on the current `main` branch. Account-level bio, website, repository pins, and social fields are separate settings and are not verified by repository commits.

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
