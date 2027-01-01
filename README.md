# Ritikesh Nimje

<p align="center">
  <img src="assets/engineering-header.svg" alt="AI systems engineering — reliable, observable and governable agentic systems" width="100%">
</p>

**GenAI Developer | Production AI Systems Engineering | Independent AI Research**

Building AI systems while developing research on delegated authority, reliability, evaluation and accountable agent behaviour.

[Portfolio](https://my-portfolio-a9ec7.web.app) · [LinkedIn](https://www.linkedin.com/in/nimje-ritikesh/) · [X](https://x.com/NimjeRitikesh) · [GitHub](https://github.com/Hrithikesh-Computer)

---

## Research direction

My long-term direction is AI research, with an engineering foundation. I am interested in how increasingly autonomous AI systems can be made reliable, evidence-aware and governable.

**Current research programme — Governed Delegated Intelligence (GDI)**

GDI investigates how authority should be granted, delegated, constrained, challenged and reviewed when AI systems act through or intervene in other AI systems.

The research separates five questions:

1. **Capability:** Can an actor perform an intervention?
2. **Authority:** Has the actor been granted permission?
3. **Epistemic warrant:** What evidence supports the stated rationale?
4. **Normative justification:** Is the intervention necessary and proportionate?
5. **Accountability:** Who can challenge, review, reverse or answer for the decision?

This is an early research programme, not a validated governance standard. Its novelty, comparative value and normative assumptions remain open to literature review and external criticism. It does not assume current AI systems are conscious or moral patients. Public research artefacts will be linked when they are ready for review.

## Engineering focus

| Problem space | Architectural point of view |
|---|---|
| **Agentic systems** | A model can propose; application policy and current authority decide whether an action may execute. |
| **LLM infrastructure** | Provider differences belong behind explicit contracts, capability rules, and bounded transport. |
| **Reliability and observability** | Failure paths should be reproducible; telemetry should explain behavior without recording sensitive payloads. |
| **Research intelligence** | Public claims should be source-linked, limitation-aware, and reviewed before publication. |

Correctness engineering—contracts, invariants, differential tests, and counterexamples—supports the work across these areas.

## Selected engineering work

### 01 · Agent authority and execution control
**[production-agentic-ai](https://github.com/Hrithikesh-Computer/production-agentic-ai)**

A set of bounded reference implementations for approval, execution-time authority checks, recovery, response delivery, and failure semantics.

- **Proof:** [Four-pillar runnable reference](https://github.com/Hrithikesh-Computer/production-agentic-ai/tree/main/examples/four-pillar-reference) · [Deterministic tests](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/examples/four-pillar-reference/test_demo.py)
- **Start:** From the repository root, install the example requirements with `python -m pip install -r examples/four-pillar-reference/requirements.txt`, then run `python examples/four-pillar-reference/four_pillar_demo.py --matrix`.
- **Boundary:** Synthetic in-memory action, deterministic fake provider, and local tracing. No live CRM, identity provider, or model integration.

### 02 · Provider boundaries and resilience
**[llm-api-resilience](https://github.com/Hrithikesh-Computer/llm-api-resilience)**

A proof of concept for canonical request/response contracts, provider capabilities, bounded transport, and normalized failures.

- **Proof:** [Architecture](https://github.com/Hrithikesh-Computer/llm-api-resilience/blob/main/docs/architecture.mmd) · [Evidence ledger](https://github.com/Hrithikesh-Computer/llm-api-resilience/blob/main/docs/EVIDENCE.md)
- **Boundary:** Offline adapter tests do not establish live provider compatibility or production reliability.

### 03 · Evidence-governed engineering automation
**[github-research-visibility](https://github.com/Hrithikesh-Computer/github-research-visibility)**

A workflow that turns configured public repository activity into source-linked engineering records and reviewable portfolio/content drafts.

- **Proof:** [Operating guide](https://github.com/Hrithikesh-Computer/github-research-visibility/blob/main/docs/END_TO_END_USER_GUIDE.md) · [Public project registry](https://github.com/Hrithikesh-Computer/github-research-visibility/blob/main/config/project_registry.json)
- **Boundary:** Generated claims and content remain review-gated. Repository activity alone does not prove correctness, deployment, performance, or business impact.

## Supporting correctness work

- [research-prerequisites](https://github.com/Hrithikesh-Computer/research-prerequisites) — a research-methodology reference for evidence appraisal, reproducibility, research design, and disciplined claims.
- [hard-problems-polya](https://github.com/Hrithikesh-Computer/hard-problems-polya) — a structured problem-solving workflow built around references, invariants, correctness arguments, tests, and independent re-solving.
- [median-two-sorted-arrays-polya](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya) — contract-specific median and order-statistic variants with differential tests and explicit input semantics.

## Interactive applications and research experiments

These projects expose different parts of the engineering and research programme. They are prototypes and learning artefacts, not validated products or professional decision authorities.

- **[Possibility Explorer](https://possibility-explorer.streamlit.app/)** — structures open-ended decisions into options, assumptions, risks, dependencies and challenge questions. Model-generated options require independent verification.
- **[Research Intelligence Lab](https://research-intelligence-lab.streamlit.app/)** — explores source-linked research discovery, provenance, topic matching and evaluation. A discovery signal is not proof of novelty or consensus.
- **[Fall-event Screening Prototype](https://github.com/Hrithikesh-Computer/fall_incident_analyser)** — experiments with local pose heuristics and optional user-consented external video review. It is not a medical device, diagnosis, or emergency alert.
- **[Client-side Interview Assistant](https://github.com/Hrithikesh-Computer/Client_Side_Interview_Assistant)** — explores browser-local inference and speech interaction. Outputs are practice aids, not objective candidate assessments.
- **[Sanskrit Document RAG](https://github.com/Hrithikesh-Computer/RAG_Sanskrit_Ritikesh_Nimje)** — an experimental retrieval notebook; Sanskrit-specific retrieval and answer quality remain unbenchmarked.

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

See [TECHNICAL_WRITING_INDEX.md](docs/TECHNICAL_WRITING_INDEX.md) for inspected architecture, replay/test anchors, failure boundaries, and open measurements.
