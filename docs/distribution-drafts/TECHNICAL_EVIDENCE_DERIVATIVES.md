# Technical distribution drafts — review only

These derivative outlines are based only on projects in the canonical public project registry. They are not publish-ready claims. Keep them unpublished until an author reviews the exact source revision, evidence links, and platform-specific wording.

## LinkedIn draft: approval is not authority

**Opening:** An approval recorded yesterday should not silently authorize an action after the underlying grant has been revoked.

**Evidence-backed points:**
- The local reference separates model advisory, approval state, and execution-time authority recheck.
- The default replay leaves approval pending and produces no mutation.
- The revocation-after-approval replay denies execution and leaves mutation absent.
- The provider is deterministic and synthetic; the mutation is in-memory.

**Boundary:** This is a local reference and test contract, not a live CRM or identity-provider integration.

**Canonical proof:** [Authority deep dive](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/docs/authority-reference-deep-dive-20261225/docs/engineering-notes/authority-reference-deep-dive.md) · [Replay tests](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/examples/four-pillar-reference/test_demo.py).

## Blog draft: why a timeout is not a retry signal

**Opening:** A timed-out generation request may already have been processed or billed. Retrying it automatically can duplicate work.

**Evidence-backed points:**
- ADR-003 chooses no implicit generation retries.
- The optional circuit breaker fails fast after configured normalized transport failures.
- A single half-open probe is allowed after the recovery timeout.
- Manual-clock and fake-client tests exercise open, recovery, and reopen behavior.

**Boundary:** No live provider matrix, automatic failover, or production reliability claim.

**Canonical proof:** [Provider resilience field note](https://github.com/Hrithikesh-Computer/llm-api-resilience/blob/main/docs/engineering-notes/provider-resilience-field-note.md).

## Blog draft: evidence is not approval

**Opening:** A source-linked engineering record is not automatically a public claim.

**Evidence-backed points:**
- The pipeline distinguishes observed, verified, author-confirmed, inferred, and unknown evidence.
- Portfolio and content generators produce drafts, not publication authority.
- Approval is bound to an exact asset revision and evidence set.
- Stale revisions and evidence mismatches fail closed.

**Boundary:** The system does not approve its own output, publish, or schedule social content automatically.

**Canonical proof:** [Evidence-governed pipeline note](https://github.com/Hrithikesh-Computer/github-research-visibility/blob/docs/evidence-governed-pipeline-deep-dive-20261225/docs/engineering-notes/evidence-governed-pipeline.md) · [Human approval runbook](https://github.com/Hrithikesh-Computer/github-research-visibility/blob/main/docs/runbooks/human-approval.md).

## Publication checklist

- [ ] Verify target repository note is merged and the URL resolves on `main`.
- [ ] Re-check source commit and exact test output.
- [ ] Remove any statement that exceeds the documented local evidence.
- [ ] Add date and source revision to the final derivative.
- [ ] Obtain human approval for the exact derivative revision.
- [ ] Publish manually only after approval; no workflow in this draft publishes or schedules content.
