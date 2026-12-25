# Case study: Turning engineering activity into reviewable research evidence

**Project:** [github-research-visibility](https://github.com/Hrithikesh-Computer/github-research-visibility)  
**Pillar:** Research intelligence and engineering automation  
**Evidence level:** Implemented workflow and configuration evidence

## The engineering problem

Engineering work is spread across repositories, pull requests, issues, decisions, and research notes. Turning that activity into a coherent portfolio creates two risks: losing the source context, and allowing generated summaries to become claims that were never checked.

The design question is how to connect project evidence and produce useful drafts without giving automation authority to publish unreviewed material.

## Design

The workflow normalizes configured public GitHub activity into source-linked records, then uses evidence analysis and cross-project relationships to support portfolio and writing drafts. A canonical public project registry separates public project metadata from private operational state. Exact-revision human approval is required before publishing generated content.

The portfolio website consumes the public registry as read-only data. The static GitHub Pages showcase is a separate publishing surface; neither consumer is treated as the source of implementation truth.

## What is implemented

- Configured public-repository ingestion and source-linked engineering records.
- Evidence analysis and cross-project relationship mapping.
- A canonical public project registry with typed relationships.
- Review-only portfolio and content drafts.
- An explicit approval gate for publication.
- Separation between public project metadata and private operational state.
- Portfolio consumption of the public registry with a fallback when it is unavailable or invalid.

## How to inspect

- [End-to-end operating guide](https://github.com/Hrithikesh-Computer/github-research-visibility/blob/main/docs/END_TO_END_USER_GUIDE.md)
- [Ecosystem integration contract](https://github.com/Hrithikesh-Computer/github-research-visibility/blob/main/docs/ECOSYSTEM_INTEGRATION.md)
- [Cross-repository quality gate](https://github.com/Hrithikesh-Computer/github-research-visibility/blob/main/docs/CROSS_REPOSITORY_QUALITY_GATE.md)
- Public portfolio registry integration: described above; implementation source is not publicly linked.
- [Live portfolio](https://my-portfolio-a9ec7.web.app/)

## Trade-offs and boundaries

The workflow optimizes for traceability and reviewability rather than autonomous publishing. Public repository activity is not proof of correctness, deployment, performance, or business impact. Generated content remains a draft until a person approves the exact revision and invokes the separate publishing workflow. Private repositories and operational state are excluded from the public registry.

## What would validate the next stage

Useful next evidence includes a current end-to-end run from ingestion through draft review, registry schema validation on the exact published revision, recovery behavior when upstream GitHub or registry access is unavailable, and a browser-level check of the live portfolio's ecosystem section. Public distribution should remain review-gated.


## Implementation and verification note

[Evidence-governed pipeline note](https://github.com/Hrithikesh-Computer/github-research-visibility/blob/docs/evidence-governed-pipeline-deep-dive-20261225/docs/engineering-notes/evidence-governed-pipeline.md). The note is tied to inspected architecture and test fixtures; it distinguishes workflow evidence from publication authority and production validation.