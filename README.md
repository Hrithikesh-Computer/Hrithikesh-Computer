# Engineering Portfolio

I explore how to make software systems reasoned about, tested, and bounded: from structured algorithm problem-solving to explicit API contracts and agent-system reliability. Across these independent projects, I focus on architecture, security boundaries, reproducible tests, and trade-offs backed by evidence. The portfolio includes educational work, proof-of-concepts, and bounded local research; it is not one integrated or production-deployed platform.

## Featured Projects

Maturity describes the checked-in evidence for a specific scope, not production
readiness: **L1** means local automated tests or deterministic evaluation;
**L2** means repeatable, bounded evidence for named slices, not production
validation.

The order below is the intended pin order. `llm-api-resilience` is shown as
pending because its local checkout does not yet have a public GitHub repository;
it is not presented as publicly verifiable evidence.

| Project | Problem | Key skill shown | Maturity | Evidence |
|---|---|---|---|---|
| [hard-problems-polya](https://github.com/Hrithikesh-Computer/hard-problems-polya) | A disciplined workflow for difficult algorithm problems | Problem decomposition, simple references, correctness reasoning, and stress testing | L1 — study framework with automated tests | [README](https://github.com/Hrithikesh-Computer/hard-problems-polya/blob/main/README.md) · [tests](https://github.com/Hrithikesh-Computer/hard-problems-polya/tree/main/tests) |
| [median-two-sorted-arrays-polya](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya) | Median and order-statistic variants with distinct input contracts | Invariants, contract design, and differential testing | L1 — tested educational library | [README](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/blob/main/README.md) · [CI workflow](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/blob/main/.github/workflows/tests.yml) |
| llm-api-resilience (publication pending) | Local proof of concept; not publicly assessable yet | Not claimed publicly until source and tests have a public repository | Not publicly assessed | No public evidence link is available yet |
| [production-agentic-ai](https://github.com/Hrithikesh-Computer/production-agentic-ai/tree/article-crm-local-evidence) | Engineering research on agent architecture and bounded reliability slices | Architecture reasoning, threat modeling, and reproducible local evidence | L2 — bounded local evidence; no production deployment claimed | [Evidence record](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/article-crm-local-evidence/EVIDENCE.md) · [tests](https://github.com/Hrithikesh-Computer/production-agentic-ai/tree/article-crm-local-evidence/tests) |

## How the Projects Fit Together

This diagram shows the portfolio narrative, not runtime dependencies or a
single integrated system.

```mermaid
flowchart LR
    reasoning["Structured problem solving<br/>hard-problems-polya"]
    algorithms["Contract-focused algorithm study<br/>median-two-sorted-arrays-polya"]
    api["LLM API resilience proof of concept<br/>local; publication pending"]
    agents["Agent reliability research<br/>production-agentic-ai"]
    reasoning -->|"reasoning and verification"| algorithms
    algorithms -->|"explicit contracts"| api
    api -->|"adjacent reliability concerns"| agents
```

Diagram source: [docs/portfolio-ecosystem.mmd](docs/portfolio-ecosystem.mmd).

## How I Work

- **Architecture:** define contracts, components, and trust boundaries before
  claiming an end-to-end capability. Keep proposed designs distinct from code
  that is actually present.
- **Testing:** use deterministic tests, simpler references, and reproducible
  evaluations where appropriate. State what a test does not measure; offline
  adapter tests do not establish model quality or live provider compatibility.
- **Security:** document threats and evidenced controls, minimize sensitive
  data, and identify gaps instead of implying that unimplemented controls
  exist.
- **Trade-offs:** prefer a small, verifiable change over broad claims. Link
  technical conclusions to source, tests, CI, or a reproducible evidence
  record.
