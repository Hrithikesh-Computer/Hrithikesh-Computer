# Governed Delegated Intelligence (GDI): public research overview

**Status:** early-stage independent research programme  
**Last updated:** 2 January 2027  
**Research maturity:** question and protocol development; exploratory local model; no independent validation claimed

## Motivation

As AI systems gain the ability to call tools, delegate subtasks, and act through other agents, a system may be technically capable of an intervention without having sufficient authority or evidence to perform it. A permission check alone also does not settle whether an intervention is proportionate, contestable, or accountable.

GDI investigates how to represent the boundary between machine-checkable delegated permission and decisions that require evidence review or institutional judgment. It is a research programme, not a deployed authorization product, compliance certification, or claim that current AI systems are conscious or moral patients.

## Candidate research question

> In a declared inter-agent intervention policy, can a typed decision procedure make the distinction between hard authority violations, incomplete or contradictory evidence, and unresolved normative or institutional questions more explicit and reproducible—while preserving legitimate urgent safety actions and keeping referral burden bounded?

This is a candidate question, not a finding or novelty claim. The current model does not estimate consciousness, sentience, welfare probability, or moral-patient status. Welfare uncertainty is the motivating context, not a measured variable in the current implementation.

## Working distinctions

1. **Capability:** can the actor technically perform the intervention?
2. **Authority:** has a legitimate source granted the relevant permission, within scope and time?
3. **Epistemic warrant:** what evidence supports the factual rationale, and what are its limits?
4. **Normative justification:** is the intervention necessary, proportionate, and consistent with the declared policy?
5. **Accountability:** who can challenge, review, reverse, or answer for the decision?

Institutional authorization and the consent or objection of an affected target are distinct. Neither should be inferred from the other.

## Candidate decision protocol

- **ALLOW:** declared machine-checkable conditions for execution are satisfied.
- **DENY:** a declared prohibition or unmet hard requirement blocks execution.
- **REFER:** the decision depends on unresolved evidence, ambiguous authority, contested interpretation, or judgment that the machine should not supply.

The labels are not claimed as original. A major open design question is how to prevent REFER from becoming an unmeasured way to avoid decisions or create delay.

## Initial study design

The current prototype compares:
- **B0 — scoped permission baseline:** actor, action, target, scope, validity, delegation, and revocation constraints.
- **B1 — intervention-sensitive candidate:** B0 plus provisional checks for intervention class, evidence, impact, reversibility, alternatives, contestability, review, and emergency constraints.

The primary synthetic scope is pause, modify, copy, and terminate. Observation is excluded. The runner executes 18 primary cases and reports case-level differences against author-written hypotheses. One disagreement (GDI-018) remains unresolved and is documented rather than tuned away.

The runner is an exploratory implementation-conformance check, not an accuracy or ethical-performance study. Synthetic cases are not representative of real-world practice. Declared source-group labels do not establish source independence, and a review flag does not establish reviewer independence.

## Related work and novelty discipline

The broad topic is not novel. Direct neighbours include:
- [Inter-AI Morality](https://digitalminds.cam/inter-ai-morality.pdf) (Caviola, Kaiser, Allen & Sebo, 2026), which discusses delegation, modification, copying, pausing, and termination.
- [AgentBound](https://arxiv.org/abs/2606.30970) (2026 preprint), combining delegated authorization, behavioural policy, permit/review/deny decisions, and verifiable governance receipts.
- [Runtime Governance for AI Agents: Policies on Paths](https://arxiv.org/abs/2603.16586) (2026 preprint), formalising context-sensitive policy evaluation over execution paths.
- [Governing Agentic AI in Enterprise Workflows](https://doi.org/10.3390/info17090923) (Jørgensen & Ma, 2026), a bounded-autonomy and delegated-authority framework.
- [AI welfare risks](https://doi.org/10.1007/s11098-025-02343-7) (Moret, 2025) and [Individuating artificial moral patients](https://doi.org/10.1007/s11098-025-02409-6) (Register, 2025), on welfare and identity/continuity concerns relevant to restriction, modification, copying, and shutdown.
- [Artificial sentience under moral uncertainty](https://doi.org/10.68336/vwpry384) (Lo Sapio, Palma & Perboli, 2026; awaiting peer review as displayed on 2 January 2027), proposing graduated precaution.

GDI must not claim to originate inter-AI morality, bounded autonomy, delegated authority, three-outcome decisions, auditability, or precaution under uncertainty. The possible contribution remains an open comparative question about how the decision boundary between hard authorization, evidence insufficiency, and institutional judgment can be represented and tested for inter-agent interventions.

## Explicit non-claims

This programme does not currently claim:
- a validated governance framework or standard;
- novelty of the decision labels or broad architecture;
- that policy compliance proves ethical legitimacy;
- that synthetic cases represent real-world institutional practice;
- that the model estimates consciousness, welfare, or moral status;
- measured reductions in harm, operational risk, or review cost;
- peer-reviewed or independently replicated results.

## What would strengthen the evidence

1. Complete a documented database search, screening log, and full-text comparison.
2. Compare directly with AgentBound, runtime-governance work, consent models, and graduated precaution frameworks.
3. Resolve GDI-018 through a documented policy decision and independent case review.
4. Freeze the case corpus, policy parameters, and analysis plan before confirmatory evaluation.
5. Obtain independent case classifications and preserve disagreement.
6. Test sensitivity to policy thresholds and emergency assumptions.
7. Invite external critique before making novelty or effectiveness claims.

## Research source of truth

The detailed working protocol, code, and application materials remain in a private research workspace. This public overview intentionally exposes the question, scope, current evidence limits, and closest related work. The existence of a private workspace is not evidence of results.
