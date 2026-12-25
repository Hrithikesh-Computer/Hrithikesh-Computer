# Ritikesh Nimje

<p align="center">
  <img src="assets/engineering-header.svg" alt="Production AI Systems Engineer — authority before execution, bounded failure, evidence you can inspect" width="100%">
</p>

**Production AI Systems Engineer**

I design AI systems where model output stays advisory, authority is checked at execution, failures are deliberate, and engineering claims point to inspectable evidence.

[Portfolio](https://my-portfolio-a9ec7.web.app) · [LinkedIn](https://www.linkedin.com/in/nimje-ritikesh/) · [X](https://x.com/NimjeRitikesh) · [GitHub](https://github.com/Hrithikesh-Computer)

---

## Repository governance

See [the branch-protection baseline](docs/BRANCH_PROTECTION.md) for the recommended `main` ruleset and repository rollout checklist. The document describes required configuration; it does not claim that settings have already been enabled.

## The engineering focus

| Problem space | Architectural point of view |
|---|---|
| **Agentic systems** | A model can propose; application policy and current authority decide whether an action may execute. |
| **LLM infrastructure** | Provider differences belong behind explicit contracts, capability rules, and bounded transport. |
| **Reliability and observability** | Failure paths should be reproducible; telemetry should explain behavior without recording sensitive payloads. |
| **Research intelligence** | Public claims should be source-linked, limitation-aware, and reviewed before publication. |

Correctness engineering—contracts, invariants, differential tests, and counterexamples—supports the work across these areas.

## Selected work

### 01 · Agent authority and execution control
**[production-agentic-ai](https://github.com/Hrithikesh-Computer/production-agentic-ai)**

A set of bounded reference implementations for approval, execution-time authority checks, recovery, response delivery, and failure semantics.

- **Proof:** [Four-pillar runnable reference](https://github.com/Hrithikesh-Computer/production-agentic-ai/tree/main/examples/four-pillar-reference) · [Deterministic tests](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/examples/four-pillar-reference/test_demo.py)
- **Start:** From the `production-agentic-ai` repository root, install the example requirements with `python -m pip install -r examples/four-pillar-reference/requirements.txt`, then run `python examples/four-pillar-reference/four_pillar_demo.py --matrix`. This replays pending, approved, and revoked-after-approval outcomes. The [merged implementation's hosted replay check](https://github.com/Hrithikesh-Computer/production-agentic-ai/actions/runs/51798240162) passed.
- **Boundary:** Synthetic in-memory action, deterministic fake provider, and local tracing. No live CRM, identity provider, or model integration.

### 02 · Provider boundaries and resilience
**[llm-api-resilience](https://github.com/Hrithikesh-Computer/llm-api-resilience)**

A proof of concept for canonical request/response contracts, provider capabilities, bounded transport, and normalized failures.

- **Proof:** [Architecture](https://github.com/Hrithikesh-Computer/llm-api-resilience/blob/main/docs/architecture.mmd) · [Evidence ledger](https://github.com/Hrithikesh-Computer/llm-api-resilience/blob/main/docs/EVIDENCE.md)
- **Boundary:** Offline adapter tests do not establish live provider compatibility or production reliability. This repository is linked as existing work; it is not part of this creative implementation change.

### 03 · Evidence-governed engineering automation
**[github-research-visibility](https://github.com/Hrithikesh-Computer/github-research-visibility)**

A workflow that turns configured public repository activity into source-linked engineering records and reviewable portfolio/content drafts.

- **Proof:** [Operating guide](https://github.com/Hrithikesh-Computer/github-research-visibility/blob/main/docs/END_TO_END_USER_GUIDE.md) · [Public project registry](https://github.com/Hrithikesh-Computer/github-research-visibility/blob/main/config/project_registry.json)
- **Boundary:** Generated claims and content remain review-gated. Repository activity alone does not prove correctness, deployment, performance, or business impact.

## Supporting correctness work

- [research-prerequisites](https://github.com/Hrithikesh-Computer/research-prerequisites) — a research-methodology reference for evidence appraisal, reproducibility, research design, and disciplined claims; a guide, not a certification or substitute for domain expertise.
- [hard-problems-polya](https://github.com/Hrithikesh-Computer/hard-problems-polya) — a structured problem-solving workflow built around references, invariants, correctness arguments, tests, and independent re-solving.
- [median-two-sorted-arrays-polya](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya) — contract-specific median and order-statistic variants with differential tests and explicit input semantics.

## How I work

1. Define the contract, assumptions, trust boundaries, and failure conditions.
2. Make authority, state transitions, and external dependencies explicit.
3. Build the smallest runnable reference that can test a specific claim.
4. Exercise negative paths with deterministic tests or reproducible experiments.
5. Publish only what the evidence supports, with limitations beside the claim.

## Professional context

I work as a GenAI Developer at 9NEXUS. Previously, I worked on backend and integration systems at Zinnia. The public repositories linked here are independent engineering work; they do not contain employer code or claim to reproduce employer systems.

---

**Working standard:** explicit contracts over implicit assumptions; failure analysis over happy-path demos; evidence over unsupported claims.


## Verified technical note

See [TECHNICAL_WRITING_INDEX.md](docs/TECHNICAL_WRITING_INDEX.md) for the inspected architecture, replay/test anchors, failure boundaries, and open measurements.