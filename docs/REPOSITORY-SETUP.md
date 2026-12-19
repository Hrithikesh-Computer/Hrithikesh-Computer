# Repository setup checklist

The following settings require GitHub UI or API changes. They have not been
applied and must not be run until the repository owner approves publication
and remote changes.

## Story order

Use the same hierarchy in the profile README, GitHub pins, website project section, and portfolio review:

1. `production-agentic-ai` — agent authority, recovery, and reliability engineering.
2. `github-research-visibility` — evidence-led automation and human-reviewed publishing.
3. `llm-api-resilience` — provider-independent LLM API boundary proof of concept.
4. `median-two-sorted-arrays-polya` — algorithm contracts and differential validation.
5. `hard-problems-polya` — structured problem-solving methodology.

Keep the profile repository itself as the landing page. Private prototypes remain supporting material and are not part of the public pin order.

The LLM repository is public. Evidence from a local non-default branch must
not be represented as evidence for the public default branch until those
changes are reviewed, pushed, and pass their own remote workflows.

## Consistent descriptions

| Repository | Suggested description |
|---|---|
| `production-agentic-ai` | Bounded local research on agent authority, reliability, and failure recovery. |
| `github-research-visibility` | Evidence-led GitHub engineering intelligence and human-reviewed publishing automation. |
| `hard-problems-polya` | Evidence-based problem solving with reference implementations, differential testing, correctness arguments, and Pólya's methodology. |
| `median-two-sorted-arrays-polya` | Contract-focused median and order-statistic algorithm variants |
| `github-research-visibility` | Evidence-led engineering intelligence and human-reviewed publishing system |
| `llm-api-resilience` | Public proof of concept for explicit LLM API boundaries and vendor isolation |

| `Hrithikesh-Computer` | Evidence-backed engineering portfolio for reliable AI systems |

## Suggested topics

Use a small, consistent topic set rather than a keyword wall:

- `algorithms`
- `problem-solving`
- `python`
- `llm`
- `reliability`
- `security`
- `agentic-ai`
- `software-architecture`
- `evidence`

Apply topics only where they accurately describe repository content.

## Social preview

Create repository-specific previews only after the public repositories and
their final titles are approved. The profile banner is a 1280x400 editable SVG
and checked-in PNG source. Previews must not contain unsupported percentages,
production-ready language, or visitor counters.

The checked-in [draft PNG](../assets/portfolio-social-preview.png) and
[editable SVG](../assets/portfolio-social-preview.svg) are design sources only.
Upload and social-preview settings remain approval-required GitHub UI/API
actions.

## Approval-required GitHub CLI commands

The commands below are a reference, not a request to execute them. Repository descriptions and topics are metadata changes; review them before applying. Pin ordering remains an account-level profile action.

The profile's canonical LinkedIn URL is https://www.linkedin.com/in/nimje-ritikesh/. The profile README links to it; the account-level social-link settings should be checked manually.

```powershell
gh repo edit Hrithikesh-Computer/hard-problems-polya --description "Evidence-backed Pólya-style study of difficult algorithm problems"
gh repo edit Hrithikesh-Computer/median-two-sorted-arrays-polya --description "Contract-focused median and order-statistic algorithm variants"
gh repo edit Hrithikesh-Computer/production-agentic-ai --description "Bounded local research on agent authority, reliability, and failure recovery"
gh repo edit Hrithikesh-Computer/Hrithikesh-Computer --description "Evidence-backed engineering portfolio for reliable AI systems"

gh repo edit Hrithikesh-Computer/hard-problems-polya --add-topic algorithms --add-topic problem-solving --add-topic python
gh repo edit Hrithikesh-Computer/median-two-sorted-arrays-polya --add-topic algorithms --add-topic python --add-topic software-architecture
gh repo edit Hrithikesh-Computer/production-agentic-ai --add-topic agentic-ai --add-topic llm --add-topic reliability --add-topic security
```

Pinning repositories is a profile UI operation and must be confirmed by the
owner; do not infer that local README order proves GitHub pin order.
