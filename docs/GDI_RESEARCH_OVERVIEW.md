# Governed Delegated Intelligence (GDI): public research overview

**Status:** early-stage research programme  
**Last updated:** 2 January 2027  
**Research maturity:** hypothesis and protocol development; no independent validation claimed

## Motivation

As AI systems gain the ability to call tools, delegate subtasks, and act through other agents, a system may be technically capable of an intervention without having sufficient authority or evidence to perform it. A single permission check can also become ambiguous when authority is inherited, narrowed, challenged, or revoked across a chain of delegation.

GDI studies how to represent and evaluate those boundaries. It is a research programme, not a deployed authorization product, compliance certification, or claim that current AI systems are conscious or moral patients.

## Candidate research question

> Can an intervention-sensitive policy layer improve the traceability and appropriate referral of consequential inter-AI interventions beyond a conventional scoped-permission baseline, without unacceptable over-blocking, when the target's possible welfare status is uncertain?

This is a question to test, not a finding or novelty claim.

## Working distinctions

The programme separates five questions that should not be collapsed into one model-generated answer:

1. **Capability:** can the actor technically perform the intervention?
2. **Authority:** has a legitimate source granted the relevant permission, within scope and time?
3. **Epistemic warrant:** what evidence supports the factual rationale, and how reliable is it?
4. **Normative justification:** is the intervention necessary, proportionate, and consistent with the applicable policy?
5. **Accountability:** who can challenge, review, reverse, or answer for the decision?

The distinction between institutional authorization and the consent of an affected person or agent is important. They are not interchangeable.

## Candidate decision protocol

A proposed three-outcome protocol is:

- **ALLOW:** the declared, machine-checkable conditions for execution are satisfied.
- **DENY:** a declared prohibition or unmet hard requirement blocks execution.
- **REFER:** the decision depends on unresolved evidence, ambiguous authority, contested interpretation, or judgment that the machine should not supply.

The three labels are a design choice, not a claim of originality. In particular, REFER must not become a way to avoid decisions or an unmeasured source of operational delay.

## Initial study design

A bounded first study is intended to compare:

- **B0 — scoped permission baseline:** a simple policy evaluator using explicit actor, action, resource, scope, and validity constraints.
- **B1 — intervention-sensitive candidate:** the same baseline with additional typed checks for intervention class, authority provenance/inheritance, evidence requirements, contestability, and referral.

The initial test corpus should be synthetic and frozen before evaluation. Each case needs a written rationale, source or scenario provenance, expected decision, and uncertainty note. The baseline and candidate should be implemented independently of the case-oracle code where feasible.

Candidate measures include:

- false ALLOW decisions;
- false DENY decisions;
- inappropriate REFER decisions;
- missed referrals on cases requiring judgment;
- decision consistency under policy-preserving transformations;
- sensitivity to thresholds and ambiguous or missing evidence;
- review burden and referral latency.

Results must report denominators, confidence or uncertainty intervals where appropriate, error examples, and disagreements between reviewers. Synthetic conformance would establish only behavior against the declared test protocol; it would not establish ethical correctness, legal validity, or real-world effectiveness.

## Related-work and novelty discipline

The topic overlaps with existing research on responsible autonomy, computational consent, multi-agent norms, public-sector authorization, bounded autonomy, and accountable agentic workflows. Relevant starting points include:

- Singh (2022), *Consent as a Foundation for Responsible Autonomy*: https://ojs.aaai.org/index.php/AAAI/article/view/21478
- Apeiron et al. (2025), *Model and Mechanisms of Consent for Responsible Autonomy*: https://ifaamas.csc.liv.ac.uk/Proceedings/aamas2025/pdfs/p133.pdf
- Apeiron (2025), *Responsible Autonomy for Hybrid Intelligence*: https://ifaamas.csc.liv.ac.uk/Proceedings/aamas2025/pdfs/p2911.pdf
- *Before agentic AI scales in government: the democratic authorization gap* (2026): https://www.frontiersin.org/journals/political-science/articles/10.3389/fpos.2026.1956489/full
- *Governing Agentic AI in Enterprise Workflows: A Bounded-Autonomy Framework for Delegated Authority and Controlled Execution* (2026): https://doi.org/10.3390/info17090923

This is a preliminary map, not a systematic review. Full-text comparison, citation chasing, documented search strategy, and independent review remain necessary. GDI does not claim novelty for consent-aware autonomy, delegated authority, permission inheritance, auditability, or ALLOW/DENY/REFER as isolated ideas.

The possible contribution, if supported by comparative evidence, is a reproducible treatment of the boundary between machine-checkable permission and intervention decisions that require evidence review, normative judgment, or independent contestation.

## Explicit non-claims

This programme does not currently claim:

- a validated governance framework or standard;
- that its decision labels are novel;
- that policy compliance proves ethical legitimacy;
- that synthetic scenarios represent real-world institutional practice;
- that an agent can independently determine legal authority, consent, or moral proportionality;
- measured reductions in harm, operational risk, or review cost;
- peer-reviewed or independently replicated results.

## What would strengthen the evidence

1. Publish a reproducible literature-search protocol and full-text comparison matrix.
2. Freeze and version the synthetic case corpus before running the evaluation.
3. Implement B0 and B1 with independently testable policy semantics.
4. Predefine the error taxonomy, metrics, thresholds, and analysis plan.
5. Obtain independent case review and preserve reviewer disagreement.
6. Run sensitivity analysis and publish negative findings.
7. Invite external critique before making a novelty or effectiveness claim.

## Research source of truth

The detailed working protocol, study artefacts, and internal research notes remain in the private GDI workspace. This public overview intentionally exposes only the research question, scope, evaluation intent, and limitations. Public readers should assess the claims above on their merits; the existence of a private workspace is not evidence of results.

---

*This page is an evolving research statement. It should be revised when the literature review, protocol, or evidence changes.*
