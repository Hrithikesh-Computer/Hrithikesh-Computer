# LinkedIn Technical Post Corrections

**Prepared:** 2026-12-20  
**Purpose:** Precise, publish-ready corrections for claims identified in the public LinkedIn activity review. These are drafts for manual review, not edits to LinkedIn.

## 1. Agent Consistency and the Problem of Shared Reference

### Mathematical correction

The original post treats four stage-level 95% alignment figures as though they necessarily multiply to 81%, and calls that an optimistic ceiling. That conclusion does not follow from four marginal 95% accuracies alone.

The multiplication is valid under an explicit independence assumption, or if each stage has a 95% conditional probability of success given that all preceding stages succeeded. Without such an assumption or conditional measurements, the joint probability is not determined by the four marginal values. Correlation does not automatically make the joint result worse; its effect depends on the structure of the errors.

### Suggested replacement

> Consider a simplified four-stage pipeline. If each stage independently preserves the intended meaning with 95% probability, the probability that all four stages preserve it is (0.95^4 \approx 81\%\). That number is an illustration, not a measured pipeline accuracy. In a real system, stage errors may be dependent, and marginal accuracy figures alone are not enough to calculate end-to-end correctness.
>
> The engineering lesson is not that accuracy always compounds according to one formula. It is that every handoff creates another place where meaning can be lost or transformed. Shared schemas, stable identifiers, explicit state contracts, and checks at boundaries make those transformations observable and testable.

### Remove or qualify

- “That 81% is a highly optimistic ceiling.”
- “If the errors aren't entirely independent ... the accuracy curve plummets much faster.”

These statements require a defined dependence model and supporting data.

## 2. Output Formatting and the Gödel-ish Problem of Self-Verification

### Mathematical correction

The expression (P(\text{Validation Fail} \mid \text{Generation Fail}) = 0) is not a general property of model self-review. It asserts a specific conditional probability without a defined validator, error population, or evaluation. A validator can catch some errors and miss others. Its detection rate must be measured against a defined set of failures.

### Suggested replacement

> A model reviewing its own output is not an independent correctness guarantee. The generation and review steps may share assumptions, blind spots, and failure patterns.
>
> External deterministic checks provide a stronger boundary for the properties they actually test: type constraints, arithmetic invariants, schema validity, allowed values, or consistency with a trusted source. They still do not guarantee overall correctness. Their value depends on coverage, test quality, and the errors they are designed to detect.
>
> In our design, deterministic code computes the underlying values first; the language model is restricted to presenting those values. This separates calculation from explanation and makes the critical boundary easier to test.

### Remove or qualify

- “Error Detection Capacity ∝ P(Validation Fail | Generation Fail) = 0.”
- “You cannot fully verify a system from entirely within itself” when presented as a mathematical theorem.
- Claims that deterministic validation proves complete correctness.

The “Gödel-ish” framing can remain as an analogy, but should not be presented as a direct application of Gödel's incompleteness theorems.

## 3. What This Project Taught Me About Engineering, Mathematics, and Meaning

The post combines several useful conceptual lenses, but some are presented as established mathematical results when they are better understood as analogies or hypotheses.

Suggested wording adjustments:

- **Agent consistency:** Refer to “a possible multiplicative effect under explicit assumptions,” not an unconditional (0.95^4) result.
- **Retrieval routing:** Say “we modelled routing as a contextual probabilistic decision” rather than claiming that ambiguity is mathematically eliminated by conditioning.
- **Query expansion:** Avoid saying precision “collapses toward zero” or that the relevant-to-total ratio degrades exponentially unless supported by measured retrieval results or a formal model.
- **Memory decay:** Describe half-life as a design analogy or tunable relevance model. Avoid implying measured human-memory dynamics or claiming that retrieval probability literally reaches zero.
- **Output verification:** State that deterministic external checks can verify specified properties, not all correctness.

### Suggested framing

> These mathematical connections were useful ways to frame engineering questions, not proofs that every production system follows the same equations. The value was in turning vague problems—drift, stale context, retrieval noise, and self-review—into explicit hypotheses that could be tested against system behavior.

## 4. Retrieval Routing as a Bayesian Decision Problem

The current post describes routing as maintaining a probability distribution and updating it with evidence. That is appropriate only if the implementation actually computes or estimates such a distribution. If the implementation uses deterministic metadata gates or heuristics, call it “Bayesian-inspired reasoning” or “context-conditioned routing,” not Bayesian inference.

Avoid saying ambiguity “evaporated.” Context can reduce ambiguity, but may not resolve it completely.

## 5. Query Expansion and the Limits of Generalization

The claim that adding dimensions without equal constraints causes the relevant-to-total ratio to degrade exponentially is not a general law for vector retrieval. The effect depends on the embedding space, candidate-generation strategy, filters, corpus, and evaluation metric.

Suggested replacement:

> Unconstrained query expansion can increase candidate volume faster than it increases useful matches. In our evaluation, the important question was whether additional candidates improved recall without an unacceptable precision cost. We therefore paired expansion with metadata constraints and evaluated the resulting retrieval set rather than assuming that more query variants were automatically better.

## Publishing checklist

Before editing LinkedIn:

- [ ] Confirm the post describes the actual implementation rather than an idealized architecture.
- [ ] Keep illustrative calculations explicitly labelled as examples.
- [ ] Add the evaluation population and metric before publishing performance claims.
- [ ] Distinguish analogy, hypothesis, measured observation, and formal result.
- [ ] Remove confidential employer details and unapproved platform/customer identifiers.
- [ ] Link to the relevant public repository evidence where it supports the claim.
- [ ] Preserve the original post's useful engineering insight while correcting only unsupported certainty.
