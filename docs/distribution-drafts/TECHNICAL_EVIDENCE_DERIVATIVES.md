# Technical distribution drafts — review only

These are derivative outlines of repository evidence, not publish-ready claims. Keep them unpublished until an author reviews the exact source revision, evidence links, and platform-specific wording.

## LinkedIn draft: approval is not authority

**Opening:** An approval recorded yesterday should not silently authorize an action after the underlying grant has been revoked.

**Evidence-backed points:**
- The local reference separates model advisory, approval state, and execution-time authority recheck.
- The default replay leaves approval pending and produces no mutation.
- The revocation-after-approval replay denies execution and leaves mutation absent.
- The provider is deterministic and synthetic; the mutation is in-memory.

**Boundary:** This is a local reference and test contract, not a live CRM or identity-provider integration.

**Canonical proof:** [Authority deep dive](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/docs/engineering-notes/authority-reference-deep-dive.md) · [Replay tests](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/examples/four-pillar-reference/test_demo.py).

## Blog draft: why a timeout is not a retry signal

**Opening:** A timed-out generation request may already have been processed or billed. Retrying it automatically can duplicate work.

**Evidence-backed points:**
- ADR-003 chooses no implicit generation retries.
- The optional circuit breaker fails fast after configured normalized transport failures.
- A single half-open probe is allowed after the recovery timeout.
- Manual-clock and fake-client tests exercise open, recovery, and reopen behavior.

**Boundary:** No live provider matrix, automatic failover, or production reliability claim.

**Canonical proof:** [Provider resilience field note](https://github.com/Hrithikesh-Computer/llm-api-resilience/blob/main/docs/engineering-notes/provider-resilience-field-note.md).

## Blog draft: evidence lineage is not scientific truth

**Opening:** Two records pointing to the same DOI are linked records—not two independent confirmations.

**Evidence-backed points:**
- Work identity is derived from DOI or canonicalized URL, not title similarity.
- Topic matches preserve method/version and source metadata.
- Retention defaults to preview; destructive rewrite requires `apply=True`.
- Invalid timestamps are retained and counted.

**Boundary:** The deterministic index does not infer source independence, scientific quality, or truth.

**Canonical proof:** [Provenance and retention note](https://github.com/Hrithikesh-Computer/research-intelligence/blob/main/docs/engineering-notes/evidence-provenance-and-retention.md).

## Publication checklist

- [ ] Verify target repository note is merged and the URL resolves on `main`.
- [ ] Re-check source commit and exact test output.
- [ ] Remove any statement that exceeds the documented local evidence.
- [ ] Add date and source revision to the final derivative.
- [ ] Obtain human approval for the exact derivative revision.
- [ ] Publish manually only after approval; no workflow in this draft publishes or schedules content.
