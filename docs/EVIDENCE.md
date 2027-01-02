# Portfolio evidence ledger

This ledger records public-repository claims and links to their supporting artifacts. Maturity is scoped to each claim: **L0** proposed; **L1** exercised by local automated tests; **L2** repeatable, bounded local evidence; **L3** validated in a representative non-production environment. None of these labels implies production readiness.

## Evidence principles

- A workflow result proves only that the configured steps passed on the recorded commit.
- A passing CI run does not prove deployment, production behavior, customer outcomes, or performance.
- Local tests, synthetic scenarios, offline provider tests, and live integration validation are distinct evidence types.
- Keep exact commit SHA, workflow URL, command, runtime, and test scope together when recording a new measurement.
- Public repository evidence does not establish the behavior of private employer systems.

## Current public project claims

<!-- evidence-snapshot:start -->
| Project | Claim | Evidence | Maturity | Last verified |
|---|---|---|---|---|
| `production-agentic-ai` | Bounded local agent-system reliability evidence: authority, approval, recovery, response delivery, and synthetic CRM workflows. | [Showcase](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/docs/SHOWCASE.md) · [Project evidence](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/docs/EVIDENCE.md) | L2 bounded local evidence. Not a deployed end-to-end agent or live CRM integration. | 2026-12-20 |
| `github-research-visibility` | Public-source ingestion, evidence analysis, knowledge graph, review-only content drafts, and an explicit publishing gate. | [End-to-end guide](https://github.com/Hrithikesh-Computer/github-research-visibility/blob/main/docs/END_TO_END_USER_GUIDE.md) · [Configuration](https://github.com/Hrithikesh-Computer/github-research-visibility/tree/main/config) | Workflow and configuration evidence. Generated content is not approved merely because it exists. | 2026-12-20 |
| `llm-api-resilience` | Proof of concept for provider-independent request/response contracts, bounded transport, normalized failures, and offline tests. | [Architecture](https://github.com/Hrithikesh-Computer/llm-api-resilience/blob/main/docs/architecture.mmd) · [Project evidence](https://github.com/Hrithikesh-Computer/llm-api-resilience/blob/main/docs/EVIDENCE.md) | L1/L2 local evidence. Offline tests do not establish live provider compatibility or production reliability. | 2026-12-20 |
| `median-two-sorted-arrays-polya` | Contract-focused algorithm variants with differential testing. | [Repository](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya) · [Tests workflow](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/actions/workflows/tests.yml) | CI test evidence on the run's recorded commit; do not transfer counts to a different commit. | 2026-12-20 |
| `hard-problems-polya` | Structured problem-solving using invariants, proof arguments, differential tests, and independent re-solving. | [Repository](https://github.com/Hrithikesh-Computer/hard-problems-polya) · [Python Tests workflow](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/workflows/python-tests.yml) | CI test evidence on the run's recorded commit; do not transfer counts to a different commit. | 2026-12-20 |
| `research-prerequisites` | Domain-agnostic research practice, evidence appraisal, reproducibility, data management, and responsible research guidance. | [Research skill checklists](https://github.com/Hrithikesh-Computer/research-prerequisites/tree/main/checklists) · [Reference frameworks](https://github.com/Hrithikesh-Computer/research-prerequisites/blob/main/REFERENCES.md) | Reference guide and self-assessment resource. It is not a credential, formal protocol, or validation of another project's results. | 2026-12-20 |
| `GDI research overview` | Early-stage research question and proposed evaluation boundary for consequential inter-agent interventions. | [Public GDI research overview](https://github.com/Hrithikesh-Computer/Hrithikesh-Computer/blob/main/docs/GDI_RESEARCH_OVERVIEW.md) | L0 hypothesis and protocol development; no independent validation or novelty claim. | 2027-01-02 |
| `Hrithikesh-Computer` profile | Public navigation to selected engineering projects, the research index, and portfolio evidence. | [Profile README](https://github.com/Hrithikesh-Computer/Hrithikesh-Computer/blob/main/README.md) · [Research index](https://github.com/Hrithikesh-Computer/Hrithikesh-Computer/blob/main/docs/research-index.md) | Presentation and navigation layer only; canonical implementation and verification evidence remain in each source repository. | 2027-01-02 |

<!-- evidence-snapshot:end -->

## Fresh default-branch verification — 2026-12-20

This is the latest inspected public default-branch snapshot. Each workflow link identifies its own run and commit; where multiple workflows ran on different commits, the table does not imply a single all-green pipeline on one SHA. These results establish only the configured checks, not production readiness, live-provider compatibility, or customer outcomes.

| Public repository | Latest inspected `main` commit | Observed workflow evidence |
|---|---|---|
| `production-agentic-ai` | `159492883ba1d31afc52576924fc192a6e2c589c` | [CI #50610337647](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/runs/50610337647), [Security #50610337646](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/runs/50610337646), and [documentation deploy #50610337633](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/runs/50610337633) passed on this SHA. |
| `github-research-visibility` | `63605886a627e62cd98131826b897c35a4c3bc3f` | [Python CI #50613871808](https://github.com/Hrithikesh-Computer/github-research-visibility/actions/runs/50613871808) passed on this SHA. [Cross-repository quality gate #50613326308](https://github.com/Hrithikesh-Computer/github-research-visibility/actions/runs/50613326308) passed on the immediately preceding main commit `46f05a32237dc3c2689fb35532c83da7ebf399c8`; it is not represented as having run on the newer SHA. |
| `research-prerequisites` | `8c44d16b9fe6833f76b5e03dfc074cf36d71eb31` | [Documentation checks #50598473936](https://github.com/Hrithikesh-Computer/research-prerequisites/actions/runs/50598473936) passed on this SHA. |
| `llm-api-resilience` | `cae06432f5e3f5cf9341c0ffecce4ce30f21f641` | [Security #50598535640](https://github.com/Hrithikesh-Computer/llm-api-resilience/actions/runs/50598535640) passed on this SHA. |
| `hard-problems-polya` | `7416dafb61b484de190be98f55b5130ced463b20` | [Python Tests #50603777348](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/runs/50603777348), [Security #50603777323](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/runs/50603777323), and [CodeQL #50612107662](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/runs/50612107662) passed on this SHA. |
| `median-two-sorted-arrays-polya` | `e9ef467977fa07f67b98fece2802f8bfa0357c6d` | [Tests #50598291206](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/actions/runs/50598291206) and [Security #50598291191](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/actions/runs/50598291191) passed on this SHA. |
| `Hrithikesh-Computer` profile | `acd9ffd88dcf8e83a4acaaa93d3579aba09dde36` | [CI #50611601223](https://github.com/Hrithikesh-Computer/Hrithikesh-Computer/actions/runs/50611601223) and [Security #50611601230](https://github.com/Hrithikesh-Computer/Hrithikesh-Computer/actions/runs/50611601230) passed on this SHA. |

The five documentation PRs reviewed separately on 20 December also reached passing PR checks: profile #14, LLM API Resilience #7, Research Prerequisites #2, GitHub Research Visibility #76, and profile #15. PR-branch checks are not substitutes for default-branch verification and the PRs remain subject to review and merge.


| `research-prerequisites` | Domain-agnostic research practice, evidence appraisal, reproducibility, data management, and responsible research guidance. | [Research skill checklists](https://github.com/Hrithikesh-Computer/research-prerequisites/tree/main/checklists) · [Reference frameworks](https://github.com/Hrithikesh-Computer/research-prerequisites/blob/main/REFERENCES.md) | Reference guide and self-assessment resource. It is not a credential, formal protocol, or validation of another project's results. |
| `Hrithikesh-Computer` profile | Public navigation to selected engineering projects, the research index, and portfolio evidence. | [Profile README](https://github.com/Hrithikesh-Computer/Hrithikesh-Computer/blob/main/README.md) · [Research index](https://github.com/Hrithikesh-Computer/Hrithikesh-Computer/blob/main/docs/research-index.md) | Presentation and navigation layer only; canonical implementation and verification evidence remain in each source repository. |

## Default-branch workflow verification — 2026-12-19 (latest inspected commits)

The runs below were queried against each repository's latest observed default-branch commit on 19 December 2026. Statuses marked **in progress** had not completed at the time of this snapshot. The linked SHA scopes every claim; a successful workflow does not establish production readiness, deployment of application code, or live-provider compatibility.

| Public repository | Latest inspected `main` commit | Workflow | Observed result |
|---|---|---|---|
| `production-agentic-ai` | `8e8061cb26882b385413ecdbe740dc0c92c95b42` | [CI #50495043617](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/runs/50495043617) | In progress |
| `production-agentic-ai` | same | [Security #50495043605](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/runs/50495043605) · [Documentation deploy #50495043711](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/runs/50495043711) | Both success |
| `github-research-visibility` | `ecdf59c7ccc9f9265840050420bc977f8c7a642b` | [Python CI #50495149850](https://github.com/Hrithikesh-Computer/github-research-visibility/actions/runs/50495149850) | Success |
| `llm-api-resilience` | `d0d4fea808abcd0f869175bbaf3236c7650edca5` | [Security #50495203475](https://github.com/Hrithikesh-Computer/llm-api-resilience/actions/runs/50495203475) | Success |
| `hard-problems-polya` | `479f9044614d258f359adaba4d87e97b2f8e6025` | [Python Tests #50495095761](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/runs/50495095761) | In progress |
| `hard-problems-polya` | same | [Security #50495095769](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/runs/50495095769) · [CodeQL #50495095768](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/runs/50495095768) | Both success |
| `median-two-sorted-arrays-polya` | `584a2b079a2c5b2f68bfd658c7d37ce0ec8f636f` | [Tests #50495249068](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/actions/runs/50495249068) | Success |
| `median-two-sorted-arrays-polya` | same | [Security #50495249027](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/actions/runs/50495249027) | In progress |
| `Hrithikesh-Computer` profile | `d9573c2977be879ca6cb80ad3cdfd6b24722a9f4` | [CI #50494930191](https://github.com/Hrithikesh-Computer/Hrithikesh-Computer/actions/runs/50494930191) · [Security #50494930168](https://github.com/Hrithikesh-Computer/Hrithikesh-Computer/actions/runs/50494930168) | Both success |

These commits include the merged reviewer-path documentation improvements in GitHub Research Visibility, LLM API Resilience, Median Algorithms, and Hard Problems Pólya. Production Agentic AI's reviewer walkthrough remains in [PR #19](https://github.com/Hrithikesh-Computer/production-agentic-ai/pull/19); it was not part of the inspected `main` commit above.

## Publication verification boundary

[Publish run #50460389936](https://github.com/Hrithikesh-Computer/github-research-visibility/actions/runs/50460389936) succeeded before the configuration-driven validation fix was merged as `e14bedd88047b245f92fa6b8b0d45f14d6ed5307`. It is not evidence that the post-fix publishing path was exercised. Post-fix Python CI and the production-readiness PR gate passed, and scheduled draft generation passed. A new explicit publish run is still required to verify the current publication path; it is intentionally not triggered as part of a documentation-only change.

## Outstanding verification

- Re-dispatch the public portfolio publishing workflow after an explicit owner review of the exact current content.
- Re-check all open Dependabot PRs after the requested rebases. A failed stale PR check must not be presented as a current-main failure.
- Verify a tagged release of `llm-api-resilience` before claiming the new release gate has validated an actual publication.
- Add only measured, commit-linked test/coverage figures; avoid unattributed snapshots.
- Keep private-state and employer/customer evidence outside this public ledger unless specifically approved and sanitized.
