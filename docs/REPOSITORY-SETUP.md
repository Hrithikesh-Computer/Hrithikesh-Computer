# Repository setup checklist

This checklist separates repository metadata ideas from account-level GitHub settings. It records recommended public positioning; it does not claim that pins, topics, descriptions, or social-preview settings have been applied.

## Public portfolio hierarchy

Use the same order in the profile README, GitHub pins, portfolio website, and review document:

1. `production-agentic-ai` — agent authority, recovery, and reliability engineering.
2. `github-research-visibility` — evidence-led engineering intelligence and human-reviewed publishing.
3. `llm-api-resilience` — provider-independent LLM API boundary proof of concept.
4. `hard-problems-polya` — structured problem-solving methodology.
5. `median-two-sorted-arrays-polya` — algorithm contracts and differential validation.

The `Hrithikesh-Computer` profile repository is the landing page rather than one of the five featured project pins. Keep private prototypes and private operational state out of the public showcase.

## Consistent repository descriptions

| Repository | Suggested description |
|---|---|
| `production-agentic-ai` | Bounded local research on agent authority, approval, recovery, response delivery, and reliability. |
| `github-research-visibility` | Evidence-led GitHub engineering intelligence and human-reviewed portfolio and content publishing automation. |
| `llm-api-resilience` | Proof of concept for canonical LLM API contracts, capability-gated adapters, and bounded transport. |
| `median-two-sorted-arrays-polya` | Contract-focused median and order-statistic algorithm variants with differential tests. |
| `hard-problems-polya` | Pólya-style problem solving with reference implementations, correctness arguments, and differential testing. |
| `Hrithikesh-Computer` | Evidence-backed engineering portfolio for reliable AI systems. |

These are wording suggestions, not verified repository metadata. Check the existing descriptions before applying any changes.

## Suggested topics

Use a small, accurate set rather than a keyword wall:

- `agentic-ai`, `llm`, `reliability`, `software-architecture`, `observability`
- `python`, `security`, `evidence`
- `algorithms`, `problem-solving` for the two Pólya repositories

Apply only topics that describe the repository's actual contents.

## LinkedIn and profile consistency

The profile README links to the canonical LinkedIn profile:

https://www.linkedin.com/in/nimje-ritikesh/

Suggested account bio:

`Production AI Systems Engineer | Agent authority, provider resilience & evidence-governed automation`

Portfolio website:

https://my-portfolio-a9ec7.web.app

The public README already includes LinkedIn, GitHub, and portfolio links. Account-level profile bio, website field, social link display, and the five pinned repositories must still be checked in GitHub profile settings; README ordering does not prove pin ordering.

## Social preview

Create repository-specific previews only after the public project descriptions and final titles are approved. The profile banner is a 1280x400 editable SVG with a checked-in PNG source. Previews must not contain unsupported percentages, production-ready language, visitor counters, or confidential employer/customer information.

The checked-in [draft PNG](../assets/portfolio-social-preview.png) and [editable SVG](../assets/portfolio-social-preview.svg) are design sources only. Upload and social-preview settings remain account/repository UI actions.

## Review-before-apply commands

The commands below are examples for a later approved metadata pass. They have not been executed.

```powershell
gh repo edit Hrithikesh-Computer/production-agentic-ai --description "Bounded local research on agent authority, approval, recovery, response delivery, and reliability"
gh repo edit Hrithikesh-Computer/github-research-visibility --description "Evidence-led GitHub engineering intelligence and human-reviewed portfolio and content publishing automation"
gh repo edit Hrithikesh-Computer/llm-api-resilience --description "Proof of concept for canonical LLM API contracts, capability-gated adapters, and bounded transport"
gh repo edit Hrithikesh-Computer/median-two-sorted-arrays-polya --description "Contract-focused median and order-statistic algorithm variants with differential tests"
gh repo edit Hrithikesh-Computer/hard-problems-polya --description "Pólya-style problem solving with reference implementations, correctness arguments, and differential testing"
gh repo edit Hrithikesh-Computer/Hrithikesh-Computer --description "Evidence-backed engineering portfolio for reliable AI systems"

gh repo edit Hrithikesh-Computer/production-agentic-ai --add-topic agentic-ai --add-topic llm --add-topic reliability --add-topic security
gh repo edit Hrithikesh-Computer/github-research-visibility --add-topic python --add-topic evidence --add-topic automation
gh repo edit Hrithikesh-Computer/llm-api-resilience --add-topic llm --add-topic python --add-topic reliability
gh repo edit Hrithikesh-Computer/median-two-sorted-arrays-polya --add-topic algorithms --add-topic python --add-topic problem-solving
gh repo edit Hrithikesh-Computer/hard-problems-polya --add-topic algorithms --add-topic python --add-topic problem-solving
```

Repository descriptions and topics are public metadata changes and should be reviewed before execution. Pinning repositories and editing account bio, website, and social links are separate profile-level actions and must be verified directly in GitHub.
