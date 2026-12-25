# Case study: Making agent authority explicit at execution time

**Project:** [production-agentic-ai](https://github.com/Hrithikesh-Computer/production-agentic-ai)  
**Pillar:** Agentic systems and orchestration  
**Evidence level:** Bounded local implementation and deterministic tests

## The engineering problem

An agent can prepare a plausible action while the conditions that authorized it change. A reviewer may approve a stale proposal, the requester's authority may be revoked, or the target record may change before execution. Treating an earlier approval as permanent permission creates a time-of-check/time-of-use gap.

The design question is therefore not simply whether an action was approved. It is whether the action is still authorized, in scope, and based on current state at the moment it executes.

## Design

The reference workflow separates proposal, review, and execution. The requester and reviewer are distinct principals. The approval captures the requested scope and relevant state. Execution performs fresh checks rather than trusting the earlier decision as an unconditional capability.

The local validation contract exercises approval, scope, expiry, stale state, policy drift, concurrency, recovery, replay, rejection, and execution. The browser simulator makes selected outcomes visible using synthetic CRM records.

## What is implemented

- Deterministic authority and policy checks in a bounded reference implementation.
- A synthetic approval workflow with independent review.
- Execution-time checks for authority, expiry, policy, and record version.
- SQLite-backed validation scenarios for transactional behavior, replay, and recovery.
- A browser-only simulator with deterministic synthetic scenarios.

## How to inspect and reproduce

- [Repository showcase](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/docs/SHOWCASE.md)
- [Validation contract](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/prototypes/crm_operational_copilot/VALIDATION-CONTRACT.md)
- [Evaluation scenarios](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/docs/evaluations.md)
- [Authority policy tests](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/main/tests/test_authority_policy.py)
- [Interactive synthetic simulator](https://agentic-ai-simulator.streamlit.app/)

## Trade-offs and boundaries

The implementation favors explicit policy checks and a small, inspectable local contract over broad agent autonomy. The simulator uses synthetic data. SQLite tests do not establish distributed consistency, tamper-resistant audit, or production durability. There is no live CRM, enterprise identity provider, deployed agent runtime, or customer validation in this case study.

## What would validate the next stage

A representative non-production integration would need authenticated identity, a real authorization source, an actual CRM sandbox, durable audit storage, concurrency testing across workers, and operational telemetry. Those integrations are future validation work, not current claims.


## Implementation and verification note

[Implementation deep dive](https://github.com/Hrithikesh-Computer/production-agentic-ai/blob/docs/authority-reference-deep-dive-20261225/docs/engineering-notes/authority-reference-deep-dive.md). The note is tied to inspected source and test fixtures; it distinguishes local evidence from deployment and live-provider validation.