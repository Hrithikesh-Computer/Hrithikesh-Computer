# Verified technical writing index

**Last reconciled:** 2 January 2027  
**Verification note:** linked pull requests below are closed and merged as of this review; this index is navigation, not a live workflow-status feed. Repository default branches remain the canonical source of current implementation state.

This index links to repository-local technical notes. It is a navigation and claim-boundary document, not a substitute for the canonical implementation or a claim that every project is production deployed.

## Writing matrix — approved public project allowlist

This public index follows the canonical [public project registry](https://github.com/Hrithikesh-Computer/github-research-visibility/blob/main/config/project_registry.json). Private or non-allowlisted repositories are intentionally omitted from this public document; their writing matrix is maintained in the private operational repository.

| Repository | Piece | Canonical proof anchors | Writing PR | Status |
|---|---|---|---|---|
| [production-agentic-ai](https://github.com/Hrithikesh-Computer/production-agentic-ai) | Architecture deep dive | `examples/four-pillar-reference/four_pillar_demo.py`, `examples/four-pillar-reference/test_demo.py`, `docs/protocol-guarantees.md` | [#64](https://github.com/Hrithikesh-Computer/production-agentic-ai/pull/64) | Open; mutation checks pending |
| [llm-api-resilience](https://github.com/Hrithikesh-Computer/llm-api-resilience) | ADR companion / failure-mode note | `src/llm_resilience/circuit_breaker.py`, `tests/test_circuit_breaker.py`, `docs/adr/ADR-003-no-implicit-retries.md` | [#32](https://github.com/Hrithikesh-Computer/llm-api-resilience/pull/32) | Merged |
| [hard-problems-polya](https://github.com/Hrithikesh-Computer/hard-problems-polya) | ADR / evidence policy | `docs/adr/ADR-001-core-and-auxiliary-tracks.md`, `ADR-002-evidence-based-solved-status.md`, `ADR-003-no-skill-score.md` | [#42](https://github.com/Hrithikesh-Computer/hard-problems-polya/pull/42) | Merged |
| [median-two-sorted-arrays-polya](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya) | Algorithm case study | `src/median_variants_polya/median_partition.py`, `docs/bug-museum.md`, `tests/test_variants.py` | [#14](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/pull/14) | Merged |
| [research-prerequisites](https://github.com/Hrithikesh-Computer/research-prerequisites) | Evidence-appraisal field guide | `checklists/evidence-appraisal.md`, README checklists and templates | [#11](https://github.com/Hrithikesh-Computer/research-prerequisites/pull/11) | Merged |
| [github-research-visibility](https://github.com/Hrithikesh-Computer/github-research-visibility) | Architecture deep dive | `docs/architecture/system-overview.md`, `docs/runbooks/human-approval.md`, approval and handoff tests | [#157](https://github.com/Hrithikesh-Computer/github-research-visibility/pull/157) | Open; public ecosystem gate pending |
| [Hrithikesh-Computer](https://github.com/Hrithikesh-Computer/Hrithikesh-Computer) | Portfolio evidence index | `README.md`, `docs/EVIDENCE.md`, `docs/case-studies/` | [#42](https://github.com/Hrithikesh-Computer/Hrithikesh-Computer/pull/42) | Merged |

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


---

## Editorial provenance

This note is part of the Ritikesh Nimje engineering portfolio. It documents inspected repository artifacts; implementation authorship and third-party attribution remain governed by Git history and the repository's `LICENSE`/`NOTICE` files. The writing convention is consistent across projects: shipped behavior, failure boundary, verification, and open evidence.
