# Portfolio evidence ledger

This ledger records public-repository claims and links to their supporting artifacts. Maturity is scoped to each claim: **L0** proposed; **L1** exercised by local automated tests; **L2** repeatable, bounded local evidence; **L3** validated in a representative non-production environment. None of these labels implies production readiness.

## Evidence principles

- A workflow result proves only that the configured steps passed on the recorded commit.
- A passing CI run does not prove deployment, production behavior, customer outcomes, or performance.
- Local tests, synthetic scenarios, offline provider tests, and live integration validation are distinct evidence types.
- Keep exact commit SHA, workflow URL, command, runtime, and test scope together when recording a new measurement.
- Public repository evidence does not establish the behavior of private employer systems.

## Current public project claims

| Project | Public claim | Evidence | Maturity / boundary |
|---|---|---|---|
| `production-agentic-ai` | Bounded local agent-system reliability evidence: authority, approval, recovery, response delivery, and synthetic CRM workflows. | [Showcase](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/docs/SHOWCASE.md) · [Project evidence](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/docs/EVIDENCE.md) | L2 bounded local evidence. Not a deployed end-to-end agent or live CRM integration. |
| `github-research-visibility` | Public-source ingestion, evidence analysis, knowledge graph, review-only content drafts, and an explicit publishing gate. | [End-to-end guide](https://github.com/Hrithikesh-Computer/github-research-visibility/blob/main/docs/END_TO_END_USER_GUIDE.md) · [Configuration](https://github.com/Hrithikesh-Computer/github-research-visibility/tree/main/config) | Workflow and configuration evidence. Generated content is not approved merely because it exists. |
| `llm-api-resilience` | Proof of concept for provider-independent request/response contracts, bounded transport, normalized failures, and offline tests. | [Architecture](https://github.com/Hrithikesh-Computer/llm-api-resilience/blob/main/docs/architecture.mmd) · [Project evidence](https://github.com/Hrithikesh-Computer/llm-api-resilience/blob/main/docs/EVIDENCE.md) | L1/L2 local evidence. Offline tests do not establish live provider compatibility or production reliability. |
| `median-two-sorted-arrays-polya` | Contract-focused algorithm variants with differential testing. | [Repository](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya) · [Tests run](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/actions/runs/50062938250) | CI test evidence on the run's recorded commit; do not transfer counts to a different commit. |
| `hard-problems-polya` | Structured problem-solving using invariants, proof arguments, differential tests, and independent re-solving. | [Repository](https://github.com/Hrithikesh-Computer/hard-problems-polya) · [Python Tests](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/runs/50063310776) | CI test evidence on the run's recorded commit; do not transfer counts to a different commit. |

## Default-branch workflow verification — 2026-12-19

| Repository | Commit | Workflow | Result |
|---|---|---|---|
| `production-agentic-ai` | `614eb1a7c72e13404c843253849e8db6945b65ee` | [CI #50485841892](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/runs/50485841892) | Success |
| `production-agentic-ai` | `614eb1a7c72e13404c843253849e8db6945b65ee` | [Security #50485841676](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/runs/50485841676) | Success |
| `production-agentic-ai` | `614eb1a7c72e13404c843253849e8db6945b65ee` | [Documentation deploy #50485841715](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/runs/50485841715) | Success |
| `github-research-visibility` | `e14bedd88047b245f92fa6b8b0d45f14d6ed5307` | [Python CI #50484377022](https://github.com/Hrithikesh-Computer/github-research-visibility/actions/runs/50484377022) | Success |
| `github-research-visibility` | `e14bedd88047b245f92fa6b8b0d45f14d6ed5307` | [Living portfolio draft #50488256212](https://github.com/Hrithikesh-Computer/github-research-visibility/actions/runs/50488256212) | Success; scheduled draft generation, not public publishing |
| `github-research-visibility` | `bdc53704a0a45b6adb7771897e874c3ddad5e6e2` | [Persistent ingestion #50484249838](https://github.com/Hrithikesh-Computer/github-research-visibility/actions/runs/50484249838) | Success |
| `github-research-visibility` | `bdc53704a0a45b6adb7771897e874c3ddad5e6e2` | [Engineering knowledge graph #50482347799](https://github.com/Hrithikesh-Computer/github-research-visibility/actions/runs/50482347799) | Success |
| `github-research-visibility` | `bdc53704a0a45b6adb7771897e874c3ddad5e6e2` | [Evidence analysis #50478661033](https://github.com/Hrithikesh-Computer/github-research-visibility/actions/runs/50478661033) | Success |
| `github-research-visibility` | `bdc53704a0a45b6adb7771897e874c3ddad5e6e2` | [Daily research PDFs #50475252371](https://github.com/Hrithikesh-Computer/github-research-visibility/actions/runs/50475252371) | Success; report artifact, not public publishing |
| `llm-api-resilience` | `5dd6638a51bfbd91a0d7a55b36fc2d4d58cd76e1` | [Security #50484323363](https://github.com/Hrithikesh-Computer/llm-api-resilience/actions/runs/50484323363) | Success; no tagged release verification |
| `hard-problems-polya` | `3d77579aa34bf49e732d2f076b64bba232e2e03c` | [Python Tests #50063310776](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/runs/50063310776) | Success |
| `hard-problems-polya` | `3d77579aa34bf49e732d2f076b64bba232e2e03c` | [Security #50063310916](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/runs/50063310916) · [CodeQL #50063311063](https://github.com/Hrithikesh-Computer/hard-problems-polya/actions/runs/50063311063) | Both success |
| `median-two-sorted-arrays-polya` | `331733bfb321a8ee3eff6a6cefe659bbc9fe4b17` | [Tests #50062938250](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/actions/runs/50062938250) · [Security #50062938225](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/actions/runs/50062938225) | Both success |

The profile repository's pre-change checks also passed: [CI #50481550125](https://github.com/Hrithikesh-Computer/Hrithikesh-Computer/actions/runs/50481550125) and [Security #50481550342](https://github.com/Hrithikesh-Computer/Hrithikesh-Computer/actions/runs/50481550342). The current documentation branch will receive its own PR checks.

## Publication verification boundary

[Publish run #50460389936](https://github.com/Hrithikesh-Computer/github-research-visibility/actions/runs/50460389936) succeeded before the configuration-driven validation fix was merged as `e14bedd88047b245f92fa6b8b0d45f14d6ed5307`. It is not evidence that the post-fix publishing path was exercised. Post-fix Python CI and the production-readiness PR gate passed, and scheduled draft generation passed. A new explicit publish run is still required to verify the current publication path; it is intentionally not triggered as part of a documentation-only change.

## Outstanding verification

- Re-dispatch the public portfolio publishing workflow after an explicit owner review of the exact current content.
- Re-check all open Dependabot PRs after the requested rebases. A failed stale PR check must not be presented as a current-main failure.
- Verify a tagged release of `llm-api-resilience` before claiming the new release gate has validated an actual publication.
- Add only measured, commit-linked test/coverage figures; avoid unattributed snapshots.
- Keep private-state and employer/customer evidence outside this public ledger unless specifically approved and sanitized.
