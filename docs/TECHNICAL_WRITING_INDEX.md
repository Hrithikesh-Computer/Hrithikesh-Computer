# Verified technical writing index

**Baseline inspected:** [`main` at `896cdf4b69346935e0ab201cabbb56576c573b5a`](https://github.com/Hrithikesh-Computer/Hrithikesh-Computer/commit/896cdf4b69346935e0ab201cabbb56576c573b5a).

This index links to repository-local technical notes. It is a navigation and claim-boundary document, not a substitute for the canonical implementation or a claim that every project is production deployed.

## Writing matrix

| Repository | Piece | Canonical proof anchors | Status |
|---|---|---|---|
| [production-agentic-ai](https://github.com/Hrithikesh-Computer/production-agentic-ai) | Architecture deep dive | `examples/four-pillar-reference/four_pillar_demo.py`, `examples/four-pillar-reference/test_demo.py`, `docs/protocol-guarantees.md` | Draft PR |
| [possibility-explorer](https://github.com/Hrithikesh-Computer/possibility-explorer) | Field guide / failure boundaries | `tests/test_explorer.py`, `tests/test_storage.py` | Draft PR |
| [llm-api-resilience](https://github.com/Hrithikesh-Computer/llm-api-resilience) | ADR companion / failure-mode note | `src/llm_resilience/circuit_breaker.py`, `tests/test_circuit_breaker.py`, `docs/adr/ADR-003-no-implicit-retries.md` | Draft PR |
| [median-two-sorted-arrays-polya](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya) | Algorithm case study | `src/median_variants_polya/median_partition.py`, `docs/bug-museum.md`, `tests/test_variants.py` | Draft PR |
| [hard-problems-polya](https://github.com/Hrithikesh-Computer/hard-problems-polya) | ADR / evidence policy | `docs/adr/ADR-001-core-and-auxiliary-tracks.md`, `ADR-002-evidence-based-solved-status.md`, `ADR-003-no-skill-score.md` | Draft PR |
| [github-research-visibility](https://github.com/Hrithikesh-Computer/github-research-visibility) | Architecture deep dive | `docs/architecture/system-overview.md`, `docs/runbooks/human-approval.md`, approval and handoff tests | Draft PR |
| [github-research-visibility-state](https://github.com/Hrithikesh-Computer/github-research-visibility-state) | Data-boundary field guide | `README.md`, private-state validation workflow | Draft PR |
| [my-portfolio-website](https://github.com/Hrithikesh-Computer/my-portfolio-website) | Public registry integration note | `src/services/publicProjectRegistry.js`, `src/components/ContactSection.js` | Draft PR |
| [my-portfolio-website-backend](https://github.com/Hrithikesh-Computer/my-portfolio-website-backend) | Contact endpoint field guide | `functions/index.js`, `functions/contactRateLimit.js`, validation workflow | Draft PR |
| [research-prerequisites](https://github.com/Hrithikesh-Computer/research-prerequisites) | Evidence-appraisal field guide | `checklists/evidence-appraisal.md`, README checklists and templates | Draft PR |
| [research-intelligence](https://github.com/Hrithikesh-Computer/research-intelligence) | Architecture / provenance case study | `src/research_intelligence/evidence_provenance.py`, `retention.py`, ADRs 0001–0002 | Draft PR |
| [personal-resilience-engineering](https://github.com/Hrithikesh-Computer/personal-resilience-engineering) | Privacy and recovery field guide | `docs/PRIVACY_AND_DATA_HANDLING.md`, `docs/RECOVERY_TESTING.md`, `tests/test_framework.py` | Draft PR |
| [fall_incident_analyser](https://github.com/Hrithikesh-Computer/fall_incident_analyser) | Heuristic failure-mode note | README analysis pipeline and source implementation | Draft PR |
| [RAG_Sanskrit_Ritikesh_Nimje](https://github.com/Hrithikesh-Computer/RAG_Sanskrit_Ritikesh_Nimje) | Experimental integration note | `code/sanskrit_rag.py`, README scope and limitations | Draft PR |
| [Client_Side_Interview_Assistant](https://github.com/Hrithikesh-Computer/Client_Side_Interview_Assistant) | Browser prototype field note | `index.html`, README speech/ONNX limitations | Draft PR |
| [Governed-Delegated-Intelligence-GDI-](https://github.com/Hrithikesh-Computer/Governed-Delegated-Intelligence-GDI-) | Not drafted | Repository tree and README were not retrievable from the connected GitHub API during this pass | Blocked: evidence unavailable |

## Portfolio case-study routing

- [Agent authority and recovery](case-studies/agent-authority-and-recovery.md) links to the canonical agent reference and replay tests.
- [LLM provider contracts](case-studies/llm-provider-contracts.md) links to provider abstraction and transport evidence.
- [Research intelligence and evidence](case-studies/research-intelligence-and-evidence.md) links to evidence lineage and deterministic analysis.

These are editorial case studies. A case-study page must continue to distinguish local synthetic tests from external integration and production evidence.

## Distribution derivatives — review drafts only

### LinkedIn outline: execution-time authority
1. Problem: approval is not a permanent capability.
2. Shipped boundary: the local reference rechecks authority immediately before a synthetic mutation.
3. Replay: pending approval produces no mutation; revocation after approval denies execution.
4. Limitation: deterministic local provider, in-memory state, no live CRM or identity provider.
5. Link: the canonical repository note and replay test.

### Blog outline: provider resilience without hidden retries
1. Canonical request/client boundary.
2. Why timeout ambiguity makes automatic generation retries unsafe.
3. Circuit breaker states and single half-open probe.
4. Failure categories and deterministic fake-transport tests.
5. Non-goals: no automatic retry, provider failover, or live provider claim.

### Release-note outline: research evidence lineage
1. DOI/URL work identity and topic-match provenance.
2. Explicit distinction between record linkage and source independence.
3. Retention preview vs explicit apply.
4. Open evaluation/measurement gaps.

No social post, article, release, or portfolio deployment is published by this index.

## Verification and open-data checklist

- [ ] Run the repository-local commands documented by each linked project on the exact commit being described.
- [ ] Confirm every relative link from the file that contains it.
- [ ] Record the tested commit SHA and workflow run URL beside any new result.
- [ ] Add benchmark corpus, sample size, environment, and measurement method before publishing a numeric claim.
- [ ] Verify hosted app revision and rendered UI independently; source commits do not prove deployment.
- [ ] Keep live-provider latency, reliability, usage, and ROI as `PENDING_MEASUREMENT` until measured.
- [ ] Keep distribution derivatives in review state until exact-revision human approval.
