# GitHub Portfolio Review and Improvement Plan

**Review date:** 2026-12-19 (refreshed after latest default-branch checks)  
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

| Repository | Inspected default-branch commit | Current workflow result (19 Dec 2026) | Interpretation |
|---|---|---|---|
| `production-agentic-ai` | `614eb1a7c72e13404c843253849e8db6945b65ee` | [CI #50485841892](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/runs/50485841892), [Security #50485841676](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/runs/50485841676), and [documentation deployment #50485841715](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/runs/50485841715) succeeded. | The earlier Markdown-link failure is no longer the current state. |
| `github-research-visibility` | `e14bedd88047b245f92fa6b8b0d45f14d6ed5307` | [Python CI #50484377022](https://github.com/Hrithikesh-Computer/github-research-visibility/actions/runs/50484377022) succeeded. | Workflow success does not imply article approval or publication. |
| `llm-api-resilience` | `40298052a7a7fda8ce3e6f11b9dab6b39dab16ea` | [Security #50492183129](https://github.com/Hrithikesh-Computer/llm-api-resilience/actions/runs/50492183129) succeeded. | No live-provider compatibility claim. |
| `hard-problems-polya` | `6675e33e738b68865f652b98cfae091958c8ecbc` | [Python Tests #50493497128](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/runs/50493497128), [Security #50493497185](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/runs/50493497185), and [CodeQL #50493497210](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/runs/50493497210) succeeded. | Keep source-reported local metrics separate from remote CI. |
| `median-two-sorted-arrays-polya` | `a29fdf794de02432bf38b15b93600e4a7fb069dd` | [Tests #50492144903](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/actions/runs/50492144903) and [Security #50492144878](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/actions/runs/50492144878) succeeded. | Preserve commit-specific verification. |
| `Hrithikesh-Computer` profile | `ad85c80c7db9fe5fd0c06d60d6c5c5ffed44f5ab` | [CI #50481550125](https://github.com/Hrithikesh-Computer/Hrithikesh-Computer/actions/runs/50481550125) and [Security #50481550342](https://github.com/Hrithikesh-Computer/Hrithikesh-Computer/actions/runs/50481550342) succeeded. | Profile README and documentation checks are green. |

### Production Agentic AI CI finding

The prior Markdown-link validation failure recorded in the older review is superseded. The latest inspected default-branch commit, `614eb1a7c72e13404c843253849e8db6945b65ee`, has successful CI, Security, and documentation-deployment runs on 19 December 2026. Retain the older failure only as historical context; do not present it as an open defect.

The CI workflow remains [`.github/workflows/ci.yml`](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/.github/workflows/ci.yml). Any future failure should be diagnosed from the exact commit and job log without weakening the configured checks.

## Work plan

### P0 — Profile discoverability

- [x] Reframe the profile headline around GenAI development and AI systems engineering.
- [x] Put the strongest engineering projects first.
- [x] Add GitHub Research Visibility as a featured project.
- [x] Link directly to the guide section explaining where generated articles are reviewed.
- [x] Add the known portfolio website link.
- [x] Add the confirmed LinkedIn URL to the profile README.
- [ ] Pin the five repositories in the order above.
- [ ] Review the account bio, website field, and public contact settings in GitHub profile settings.

### P0 — CI integrity

- [x] Recheck the newer Production Agentic AI default-branch CI, Security, and documentation-deployment runs; all three succeeded on the inspected commit.
- [ ] Keep future evidence updates SHA-pinned and separate from local test snapshots.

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
5. The canonical LinkedIn URL is now present in the profile README; pin ordering and account-level bio/website settings still require a manual check.

## Acceptance criteria

- The profile communicates current professional direction in its first screen.
- The three strongest engineering projects are discoverable within one click.
- Each project landing page explains what can be run, what evidence exists, and what is not implemented.
- Every CI status claim links to a dated, commit-specific workflow run.
- No private state, credentials, generated unapproved article, or unsupported production claim is exposed.
- The Production Agentic AI CI matrix and security workflow pass after the Markdown-link defect is corrected.
