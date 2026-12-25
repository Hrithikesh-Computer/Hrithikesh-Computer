# Case study: Isolating application code from LLM provider behavior

**Project:** [llm-api-resilience](https://github.com/Hrithikesh-Computer/llm-api-resilience)  
**Pillars:** LLM infrastructure; reliability, observability and evaluation  
**Evidence level:** Proof of concept with bounded local tests

## The engineering problem

Applications that call model providers directly can inherit provider-specific request formats, response shapes, capability differences, and error behavior throughout the codebase. Changing providers then becomes more than changing an endpoint: application logic can become coupled to vendor details.

The design question is how to define a stable application-facing contract while making provider capabilities and transport limitations explicit.

## Design

The proof of concept introduces canonical request, response, and client interfaces. Provider adapters translate between those contracts and provider-specific wire formats. Capability policy controls which request fields are supported. The HTTPS transport applies explicit bounds and normalizes failures so callers do not need to interpret arbitrary provider responses.

## What is implemented

- Canonical request/response and client abstractions.
- Capability policies for supported fields and restricted vendor passthrough.
- Bounded HTTPS transport with request/response limits and same-origin redirect restrictions.
- Normalized transport and provider failures.
- Deterministic offline adapter tests using fixtures and fake transports.
- A Streamlit laboratory with offline scenarios and an optional, separately gated Groq live mode.

## How to inspect and reproduce

- [Repository README and setup](https://github.com/Hrithikesh-Computer/llm-api-resilience)
- [Architecture](https://github.com/Hrithikesh-Computer/llm-api-resilience/blob/main/docs/architecture.mmd)
- [Reliability notes](https://github.com/Hrithikesh-Computer/llm-api-resilience/blob/main/docs/reliability.md)
- [Evaluation notes](https://github.com/Hrithikesh-Computer/llm-api-resilience/blob/main/docs/evaluations.md)
- [Interactive provider laboratory](https://llm-provider-resilience-lab.streamlit.app/)

## Trade-offs and boundaries

The abstraction deliberately exposes capability limits rather than pretending every provider supports identical features. Offline tests are deterministic and safe to reproduce, but they do not prove live provider compatibility, model quality, production latency, throughput, automatic retries, circuit breaking, cancellation, or fallback behavior. A single live request is not a reliability benchmark.

## What would validate the next stage

The next validation step is a repeatable compatibility matrix across supported providers and models, including contract tests against real provider endpoints, timeout and cancellation behavior, rate-limit handling, cost and latency measurement, and tracing of request outcomes. Results should be reported with the exact provider, model, date, environment, and sample size.


## Implementation and verification note

[Provider resilience field note](https://github.com/Hrithikesh-Computer/llm-api-resilience/blob/docs/provider-resilience-field-note-20261225/docs/engineering-notes/provider-resilience-field-note.md). The note is tied to inspected source and test fixtures; it distinguishes local evidence from deployment and live-provider validation.