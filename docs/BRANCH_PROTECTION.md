# GitHub Branch Protection Baseline

This document defines the recommended protection baseline for the public and private repositories in this engineering portfolio. It is a configuration specification, **not evidence that branch protection is enabled**.

The connected GitHub integration could not read branch-protection/ruleset settings for the audited repositories. Apply and verify these controls in each repository's Settings → Rules → Rulesets (or Branches → Branch protection rules).

## Required baseline for `main`

1. Require pull requests before merging.
2. Require at least one approval from a reviewer other than the PR author where a second reviewer is available. For a single-maintainer repository, use explicit self-review plus passing checks and retain the audit trail rather than pretending a second reviewer exists.
3. Dismiss stale approvals when new commits materially change the diff.
4. Require approval of the most recent reviewable push when supported.
5. Require all conversations to be resolved.
6. Require the repository's actual CI and security checks to pass. Do not configure guessed check names; select the exact names emitted by the current default-branch workflows.
7. Require branches to be up to date only where the repository's workflow cost and merge model make this practical.
8. Block force pushes and deletion of `main`.
9. Do not allow bypass by default. Any emergency bypass must be intentional, attributable, and documented.
10. Keep GitHub Actions' default token permissions read-only. Grant write permissions only to the individual jobs that need them.

## Security controls

- Enable secret scanning and push protection where available.
- Enable Dependabot alerts and security updates where supported.
- Enable CodeQL or an equivalent static-analysis workflow for supported languages.
- Require dependency and secret checks for release-critical repositories.
- Restrict Actions to approved actions and reusable workflows where the repository's dependency model permits it.
- Pin third-party Actions to verified full commit SHAs and review SHA updates.
- Use OIDC/short-lived credentials for cloud publishing where supported; avoid long-lived service-account keys.
- Protect release and deployment environments with required reviewers. Keep production deployment separate from preview deployment.
- Require signed commits only after contributor signing is operationally supported; do not turn on a rule that would block legitimate maintenance without a recovery path.

## Repository rollout order

| Repository | Primary checks to select after verifying current workflow names |
|---|---|
| `my-portfolio-website` | Firebase Hosting build/preview, tests, brand-token check |
| `my-portfolio-website-backend` | Function tests, lint, production dependency audit |
| `Client_Side_Interview_Assistant` | JavaScript syntax validation |
| `RAG_Sanskrit_Ritikesh_Nimje` | RAG export structure and syntax validation |
| `fall_incident_analyser` | JavaScript application validation |
| `production-agentic-ai` | CI matrix, mutation checks, Gitleaks, CodeQL, SBOM |
| `Hrithikesh-Computer` | Profile tests, Gitleaks, CodeQL |
| `hard-problems-polya` | Python tests, package smoke, dependency audit, Gitleaks, CodeQL |
| `median-two-sorted-arrays-polya` | Python tests, quality/audit, Gitleaks, CodeQL |
| `llm-api-resilience` | Tests, evaluation, lint, type checks, dependency audit, Gitleaks, CodeQL |
| `github-research-visibility` | CI, readiness, Gitleaks, dependency audit, CodeQL, SBOM |
| `github-research-visibility-state` | Private-state schema and hand-off validation |
| `research-prerequisites` | Markdown links, lint, compile, unit tests |
| `research-intelligence` | Python tests, package build, security scan, dependency audit |
| `personal-resilience-engineering` | Validation and secret scan |
| `Governed-Delegated-Intelligence-GDI-` | Establish baseline CI before making checks mandatory |
| `possibility-explorer` | Python tests, Gitleaks, dependency audit, CodeQL, SBOM |

## Safe rollout procedure

1. Inspect the default branch's latest successful workflow runs.
2. Select exact required check names from those runs.
3. Enable the ruleset in evaluate mode or on a test branch if available.
4. Verify a normal PR is blocked when a required check fails and can merge when all requirements pass.
5. Verify emergency recovery and administrator-bypass policy.
6. Record the ruleset ID, scope, bypass list, and verification date in the repository's security documentation.

Do not make deployment, release, or signing checks required until they are reliable and their failure modes are understood.
