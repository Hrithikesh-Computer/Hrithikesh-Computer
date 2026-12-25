# Profile presentation and manual publishing spec

This document is the source of truth for account-level copy and visual handoff. Repository changes are proposed through pull requests; GitHub profile settings and repository social-preview settings require an account owner.

## Approved identity

- **GitHub bio:** Production AI Systems Engineer | Agent authority, provider resilience & evidence-governed automation.
- **LinkedIn headline:** Production AI Systems Engineer | Agentic Systems · LLM Infrastructure · Reliability & Governance
- **LinkedIn opening:** I work on the boundaries that make AI systems dependable: who can act, how providers fail, what gets observed, and what evidence supports a claim.

## Pin order

1. `production-agentic-ai` — agent authority, approval, execution-time recheck, and failure semantics.
2. `llm-api-resilience` — canonical provider contracts and bounded transport. Existing repo; no files changed in this pass.
3. `github-research-visibility` — source-linked evidence and review-gated portfolio automation.
4. `hard-problems-polya` — correctness workflow and independent re-solving.
5. `median-two-sorted-arrays-polya` — focused algorithm contracts and differential tests.

Do not pin `research-intelligence`: it is private.

## Visual system

Use the existing canonical tokens in `brand/tokens.css` and `docs/BRAND_SYSTEM.md`:

- Canvas `#F7F8FA`; surface `#FFFFFF`; ink `#172033`; muted `#5F6B7A`; border `#DDE3EC`.
- Accent `#3157D5`; accent subtle `#E9EEFF`; deep `#111A2E`; on-dark `#F7F9FC`; on-dark muted `#C3CDE0`; soft accent `#B9F3DD`.
- Headings: Manrope. Body: DM Sans. Fallbacks: system sans-serif.
- Keep the header as a dark, high-contrast panel so its foreground/background pairs remain stable in both GitHub light and dark themes. Avoid theme-dependent CSS and external fonts in GitHub-rendered SVGs.

## Social preview export specs

The SVGs in `assets/` are editable vector masters. GitHub repository social-preview settings accept raster image formats; export each relevant master to PNG at 1200×630 before uploading.

- `social-preview-profile.svg` → profile repository social preview.
- `social-preview-agentic-authority.svg` → `production-agentic-ai` repository social preview.
- `social-preview-evidence-governance.svg` → `github-research-visibility` repository social preview.
- `social-preview-llm-provider-boundaries.svg` → `llm-api-resilience` repository social preview.

Keep a 72px safe margin, no small text, no badges, and no claims beyond the linked evidence. The LLM card describes the canonical contract and bounded transport; it does not imply live-provider validation or automatic retry.

## Manual account steps

1. Open GitHub → profile → Edit profile; update the bio using the exact copy above.
2. Pin repositories in the order listed above. GitHub pin changes are account-level settings and are not changed by repository commits.
3. Export the four SVG masters to PNG (1200×630) and upload them in each relevant repository's Settings → General → Social preview. Keep the SVG masters committed for future edits.
4. Review the profile README in both GitHub light and dark themes and at a narrow mobile width. Confirm that the header image scales without horizontal scrolling and all links resolve.
5. Open each repository social preview in GitHub after upload; verify crop, text legibility, and contrast.

## Evidence and publication boundary

The profile references only public repositories. Private Research Intelligence work is not listed. The provider-resilience repository is linked as existing work but is not modified by this implementation pass. No LinkedIn/X post is published by this change.
