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

| Repository | Run | Result | Interpretation |
|---|---|---|---|
| `production-agentic-ai` | [CI #50485841892](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/runs/50485841892) | Success | The latest inspected main CI run passed after the evidence-ledger refresh. |
| `production-agentic-ai` | [Security #50485841676](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/runs/50485841676) | Success | Security workflow passed on the same merge commit. |
| `production-agentic-ai` | [Docs deploy #50485841715](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/runs/50485841715) | Success | Documentation Pages deployment succeeded. |
| `github-research-visibility` | [Python CI #50484377022](https://github.com/Hrithikesh-Computer/github-research-visibility/actions/runs/50484377022) | Success | CI passed on the configuration-driven publication-validation merge. |
| `github-research-visibility` | [Living portfolio draft #50488256212](https://github.com/Hrithikesh-Computer/github-research-visibility/actions/runs/50488256212) | Success | Scheduled draft generation succeeded; this is not a public publish. |
| `github-research-visibility` | [Ingestion #50484249838](https://github.com/Hrithikesh-Computer/github-research-visibility/actions/runs/50484249838) | Success | Scheduled public-repository ingestion succeeded. |
| `github-research-visibility` | [Evidence analysis #50478661033](https://github.com/Hrithikesh-Computer/github-research-visibility/actions/runs/50478661033) | Success | Scheduled evidence analysis succeeded. |
| `github-research-visibility` | [Knowledge graph #50482347799](https://github.com/Hrithikesh-Computer/github-research-visibility/actions/runs/50482347799) | Success | Scheduled knowledge graph workflow succeeded. |
| `github-research-visibility` | [Daily PDFs #50475252371](https://github.com/Hrithikesh-Computer/github-research-visibility/actions/runs/50475252371) | Success | Report generation succeeded; artifact workflow, not public publishing. |
| `llm-api-resilience` | [Security #50484323363](https://github.com/Hrithikesh-Computer/llm-api-resilience/actions/runs/50484323363) | Success | Security workflow passed on the release-gate merge. No tagged PyPI release was tested. |
| `hard-problems-polya` | [Python Tests #50063310776](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/runs/50063310776) | Success | Default-branch test workflow passed on its recorded commit. |
| `hard-problems-polya` | [Security #50063310916](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/runs/50063310916) · [CodeQL #50063311063](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/runs/50063311063) | Success | Both supporting workflows passed. |
| `median-two-sorted-arrays-polya` | [Tests #50062938250](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/actions/runs/50062938250) · [Security #50062938225](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/actions/runs/50062938225) | Success | Both workflows passed on their recorded commit. |
| Profile repository | [CI #50481550125](https://github.com/Hrithikesh-Computer/Hrithikesh-Computer/actions/runs/50481550125) · [Security #50481550342](https://github.com/Hrithikesh-Computer/Hrithikesh-Computer/actions/runs/50481550342) | Success | Both workflows passed before this documentation PR. |

### Publication status — do not overstate

The successful explicit publish run [#50460389936](https://github.com/Hrithikesh-Computer/github-research-visibility/actions/runs/50460389936) predates the merge of the configuration-driven validation fix (commit `e14bedd88047b245f92fa6b8b0d45f14d6ed5307`). Therefore it does not verify the post-fix publication path. The post-fix CI and production-readiness PR gates passed, and scheduled draft generation passed. A fresh manual publish run remains a separate, owner-approved action because it can change public Pages content.

## Open dependency updates

The following PRs were open at review time. A rebase was requested from Dependabot so that checks run against current main; none is merged by this review.

| Repository | PR | Current issue / action |
|---|---|---|
| `production-agentic-ai` | [#9](https://github.com/Hrithikesh-Computer/production-agentic-ai/pull/9) | Old branch failed mutation checks. Rebase and inspect current matrix before merge. |
| `hard-problems-polya` | [#18](https://github.com/Hrithikesh-Computer/hard-problems-polya/pull/18) | Old test run failed to import `polya_tools`; rebase and verify current packaging/install step. |
| `hard-problems-polya` | [#17](https://github.com/Hrithikesh-Computer/hard-problems-polya/pull/17) | Old test run failed to import `polya_tools`; review package discovery and optional dependency changes after rebase. |
| `hard-problems-polya` | [#13](https://github.com/Hrithikesh-Computer/hard-problems-polya/pull/13) | Old test run failed to import `polya_tools`; verify package configuration is retained. |
| `hard-problems-polya` | [#3](https://github.com/Hrithikesh-Computer/hard-problems-polya/pull/3) | Checkout action update had passing Python, CodeQL, and Security checks on its recorded commit; rebase requested for current-main confirmation. |
| `median-two-sorted-arrays-polya` | [#1](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/pull/1) | Checkout action update had passing tests and security on its recorded commit; rebase requested for current-main confirmation. |
| `llm-api-resilience` | [#1](https://github.com/Hrithikesh-Computer/llm-api-resilience/pull/1) | Checkout action update had Security success; no full test workflow was observed for that PR. Rebase requested. |

Do not weaken test assertions, package discovery, mutation checks, or security gates to force a green result. Merge only after fresh checks pass and the dependency changes are compatible.

## LinkedIn and professional positioning

The public LinkedIn snapshot and portfolio communicate a consistent direction around enterprise agentic AI, LangGraph, RAG, tool orchestration, observability, and reliability. Keep the profile headline aligned with the public GitHub evidence:

`GenAI Developer | Enterprise Agentic AI | LangGraph, RAG & LLM Infrastructure | Observability & Reliability`

Use outcome metrics only when they are approved for disclosure and traceable to a source. Useful categories include latency percentiles, workflow completion time, evaluation quality, retrieval quality, human-review rate, cost, and adoption. Do not publish employer/customer identifiers, proprietary prompts, internal diagrams, private data, or unsupported performance claims.

Technical posts should label mathematical examples as illustrative when they rely on independence assumptions. For example, multiplying four stage reliabilities of 0.95 assumes independent stages; it is not automatically a measured end-to-end system accuracy. Same-model self-checking should not be described as independent verification or a guarantee of correctness.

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
