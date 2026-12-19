# GitHub Portfolio Review and Improvement Plan

**Review date:** 2026-12-19  
**Account:** [Hrithikesh-Computer](https://github.com/Hrithikesh-Computer)  
**Purpose:** Make the portfolio easier to evaluate while preserving evidence boundaries and repository scope.

## Executive assessment

The portfolio has a coherent technical direction: agentic-system reliability, LLM infrastructure, evidence-led automation, and correctness engineering. Its strongest differentiator is the combination of bounded implementation work, explicit limitations, architecture decisions, and reproducible verification.

The main gaps are discoverability, demonstration quality, consistency of verification provenance, and representative external validation. The remedy is not to create more repositories. It is to make the strongest existing work easier to inspect and to validate one integrated system in a representative environment.

## Portfolio hierarchy

Use this order in the profile README and pinned repositories:

1. `production-agentic-ai` — agent authority, recovery, and reliability engineering.
2. `github-research-visibility` — evidence-led automation and human-reviewed publishing.
3. `llm-api-resilience` — provider-independent LLM API boundary proof of concept.
4. `median-two-sorted-arrays-polya` — algorithm contracts and differential validation.
5. `hard-problems-polya` — structured problem-solving methodology.

The profile README has been revised to follow this hierarchy. Pinned repositories and account-level bio/website settings still require a manual GitHub profile review.

## Verified repository and CI snapshot

The following statuses were read from GitHub Actions on 2026-12-19. They are workflow outcomes, not claims about deployment or production behavior.

| Repository | Latest inspected default-branch workflow | Observed result | Follow-up |
|---|---|---|---|
| `production-agentic-ai` | [CI run #50063158242](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/runs/50063158242) | Failed in every Python matrix job at **Check Markdown links**; subsequent checks were skipped. | Fix the local Markdown-link findings, then rerun the full matrix. |
| `production-agentic-ai` | [Security run #50063158338](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/runs/50063158338) | Success | Keep separate from CI status. |
| `github-research-visibility` | [Python CI #50467432991](https://github.com/Hrithikesh-Computer/github-research-visibility/actions/runs/50467432991) | Success | Preserve the current validation gate. |
| `github-research-visibility` | [Portfolio publish #50460389936](https://github.com/Hrithikesh-Computer/github-research-visibility/actions/runs/50460389936) | Success | This records a successful explicit publish workflow, not automatic approval. |
| `llm-api-resilience` | [Security #50063224179](https://github.com/Hrithikesh-Computer/llm-api-resilience/actions/runs/50063224179) | Success | Live-provider compatibility remains unverified. |
| `hard-problems-polya` | [Python Tests #50063310776](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/runs/50063310776) | Success | Retain evidence-led status reporting. |
| `median-two-sorted-arrays-polya` | [Tests #50062938250](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/actions/runs/50062938250) | Success | Keep test and coverage figures tied to exact commits. |

### Production Agentic AI CI finding

The latest inspected default-branch run fails at the local Markdown-link validation step on all five configured Python versions (3.11–3.15). Lint passes first; the remaining checks are skipped after the link check fails. This supersedes the older December 17 note that focused on the Python 3.14 mutation-check step. Do not describe the current CI as failing only on Python 3.14.

The current workflow is [`.github/workflows/ci.yml`](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/.github/workflows/ci.yml); the checker is [`scripts/check_markdown_links.py`](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/scripts/check_markdown_links.py). The job-step summary identifies the failing step, but the exact broken targets still need to be obtained from the job log or reproduced locally before changing references. Do not disable the checker or weaken its validation to make CI green.

## Work plan

### P0 — Profile discoverability

- [x] Reframe the profile headline around GenAI development and AI systems engineering.
- [x] Put the strongest engineering projects first.
- [x] Add GitHub Research Visibility as a featured project.
- [x] Link directly to the guide section explaining where generated articles are reviewed.
- [x] Add the known portfolio website link.
- [ ] Add the LinkedIn link after confirming the canonical profile URL.
- [ ] Pin the five repositories in the order above.
- [ ] Review the account bio, website field, and public contact settings in GitHub profile settings.

### P0 — CI integrity

- [ ] Reproduce the Production Agentic AI Markdown-link checker failure from the exact failing commit.
- [ ] Fix broken local paths or heading fragments without weakening the checker.
- [ ] Run the full CI matrix and security workflow on the proposed change.
- [ ] Update the repository evidence ledger only after the new hosted workflow result is available.

### P1 — Project demonstrations

- [ ] Production Agentic AI: add a concise visual walkthrough of the local CRM approval/recovery simulation, clearly labeled as local SQLite evidence.
- [ ] GitHub Research Visibility: show the end-to-end pipeline and representative generated article, evidence ledger, review record, and public output. Keep private state and secrets out of screenshots.
- [ ] LLM API Resilience: add a compact provider-adapter contract demonstration and preserve the explicit no-live-compatibility boundary.
- [ ] Median Algorithms: add one clear partition/invariant diagram linked to the base contract.
- [ ] Hard Problems Pólya: surface one completed investigation from problem statement through proof, tests, and independent re-solve.

### P1 — Evidence provenance

Every public verification claim should identify, where applicable:

- Repository and exact commit SHA.
- Branch and workflow run URL.
- Runtime / operating system.
- Exact command.
- Test count and outcome.
- Coverage scope and whether it was measured locally or in CI.
- Known exclusions, skips, xfails, and limitations.

Never combine local coverage from one checkout with remote CI test counts from another commit as if they were one run.

### P2 — Representative validation

Choose one integrated agentic workflow and validate it end-to-end in a non-production environment. The target should include a real model provider, controlled tool execution, explicit human approval, state persistence, tracing, evaluation, failure injection, and a reproducible deployment path.

This is future work, not a current portfolio capability. Do not add a new repository until the implementation scope and success criteria are clear.

## Manual GitHub account actions

The available repository operations can update repository files and open pull requests, but account-level profile controls are not changed by editing the profile README. After the profile README change is reviewed:

1. Open [GitHub profile](https://github.com/Hrithikesh-Computer).
2. Pin the five repositories in the hierarchy above.
3. Set the profile bio to: `GenAI Developer | Agentic AI Systems | LLM Infrastructure | Systems Reliability`.
4. Set the website field to [my-portfolio-a9ec7.web.app](https://my-portfolio-a9ec7.web.app).
5. Add the canonical LinkedIn URL if desired.

## Acceptance criteria

- The profile communicates current professional direction in its first screen.
- The three strongest engineering projects are discoverable within one click.
- Each project landing page explains what can be run, what evidence exists, and what is not implemented.
- Every CI status claim links to a dated, commit-specific workflow run.
- No private state, credentials, generated unapproved article, or unsupported production claim is exposed.
- The Production Agentic AI CI matrix and security workflow pass after the Markdown-link defect is corrected.
