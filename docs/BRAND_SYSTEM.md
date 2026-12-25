# Canonical Brand System

**Status:** Proposed baseline for review  
**Identity:** Production AI Systems Engineer  
**Positioning:** Designing reliable, observable and controllable AI systems.  
**Direction:** Minimal, editorial, engineering-led

This system aligns presentation without changing product behavior, evidence standards, security boundaries, or the technical identity of individual projects. Product-specific terminology remains where it describes a real capability.

## 1. Brand principles

1. **Evidence before assertion.** Describe what exists, what was tested, and what remains unverified.
2. **Clarity before spectacle.** Prefer legible hierarchy, restrained color, and direct labels over decorative effects.
3. **Control is explicit.** Distinguish suggestions, drafts, approvals, and executed actions.
4. **Systems over hype.** Explain boundaries, failure handling, provenance, and trade-offs.
5. **One identity, distinct products.** Shared visual and verbal rules; product-specific names, workflows, and domain language.

## 2. Design tokens

The canonical source is `brand/tokens.css`. Use semantic tokens in components; do not scatter raw palette values through new UI code.

### Palette

| Role | Token | Value | Use |
|---|---|---:|---|
| Main page | `--color-canvas` | `#F7F8FA` | App/page background |
| Raised surface | `--color-surface` | `#FFFFFF` | Cards, panels, forms |
| Subtle surface | `--color-surface-subtle` | `#EEF1F6` | Quiet grouping, chips |
| Main text | `--color-ink` | `#172033` | Headings and body |
| Secondary text | `--color-muted` | `#5F6B7A` | Supporting copy |
| Disabled text | `--color-disabled` | `#778395` | Disabled controls only |
| Border | `--color-border` | `#DDE3EC` | Dividers and control outlines |
| Primary accent | `--color-accent` | `#3157D5` | Primary action, links, selected state |
| Accent subtle | `--color-accent-subtle` | `#E9EEFF` | Selected/hover backgrounds |
| Deep surface | `--color-deep` | `#111A2E` | Hero, dark navigation, footer |
| On-dark text | `--color-on-dark` | `#F7F9FC` | Text on deep surfaces |
| On-dark muted | `--color-on-dark-muted` | `#C3CDE0` | Supporting text on deep surfaces |
| Secondary accent | `--color-accent-soft` | `#B9F3DD` | Small highlights on dark surfaces; never body text on white |
| Success | `--color-success` | `#18734E` | Confirmed success only |
| Warning | `--color-warning` | `#8A5A00` | Caution / needs review |
| Danger | `--color-danger` | `#B42318` | Errors / destructive states |
| Info | `--color-info` | `#2458A6` | Neutral information |

Status colors always pair with text or an icon; color alone must not communicate state. Validate actual foreground/background pairs at WCAG AA in the rendered component.

### Typography

- Display and headings: **Manrope**, weights 600–800.
- Body and controls: **DM Sans**, weights 400–700.
- Fallback: `system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif`.
- Do not use all-caps for sentences. Uppercase eyebrow labels are optional and short.

| Token | Size | Typical use |
|---|---:|---|
| `--type-xs` | 0.75rem | Metadata, helper labels |
| `--type-sm` | 0.875rem | Supporting labels |
| `--type-md` | 1rem | Body and controls |
| `--type-lg` | 1.125rem | Lead/supporting copy |
| `--type-xl` | 1.375rem | Small section heading |
| `--type-2xl` | 1.75rem | Section heading |
| `--type-3xl` | 2.25rem | Page heading |
| `--type-display` | clamp(2.5rem, 6vw, 4.5rem) | One primary hero heading |

Body line-height: 1.6–1.75. Heading line-height: 1.1–1.25. Keep long-form reading measure near 65–75 characters.

### Spacing, radius, borders

Use a 4px base spacing scale: `--space-1: 0.25rem`, `--space-2: 0.5rem`, `--space-3: 0.75rem`, `--space-4: 1rem`, `--space-5: 1.25rem`, `--space-6: 1.5rem`, `--space-8: 2rem`, `--space-10: 2.5rem`, `--space-12: 3rem`, `--space-16: 4rem`.

- Control radius: 8–10px.
- Card radius: 16px.
- Large feature/hero radius: 20–24px.
- Pill radius: reserved for compact tags or a clearly primary CTA; do not make every panel a pill.
- Default border: 1px solid `--color-border`.
- Shadows: low contrast and used only to establish elevation; never as a substitute for borders.

### Motion

- Feel: quiet, purposeful, short.
- Use 120–200ms for hover/focus transitions; 180–260ms for panel transitions.
- Avoid parallax, continuous decorative animation, and motion that competes with reading.
- Respect `prefers-reduced-motion: reduce`; no essential information may depend on animation.

## 3. Voice and content rules

### Pillars

- **Precise:** name the actual component, boundary, and scope.
- **Measured:** distinguish implementation from validation and local evidence from production behavior.
- **Useful:** lead with what a person can do or understand.
- **Accountable:** state limitations, prerequisites, and next actions plainly.

### Preferred language

Use: `designed`, `implemented`, `tested`, `measured`, `observed`, `supports`, `bounded`, `reviewed`, `not yet verified`.

Choose verbs that match evidence:
- Source exists → “implements” or “contains”.
- Automated test passes → “tests cover” or “CI passed for this commit”.
- Live integration exercised → state the exact environment and scope.
- Not verified → say “not verified” or omit the claim.

### Avoid

- “Revolutionary”, “game-changing”, “cutting-edge”, “next-generation”, “seamless”, “world-class”, “best-in-class”, “unleash”, “supercharge”.
- “Fully autonomous”, “production-ready”, “enterprise-grade”, “secure by design”, or quantified impact unless independently evidenced for the exact scope.
- Fake urgency, generic AI promises, unsupported customer outcomes, invented adoption/performance metrics, and empty superlatives.

### CTA vocabulary

Use direct, scope-specific labels:
- **View project** — opens a project overview.
- **Read the evidence** — opens evidence or evaluation.
- **Explore the demo** — opens a runnable demo; state sign-in or access requirements nearby.
- **View source** — opens source code.
- **Contact** — opens the contact path.

Avoid “Learn more” when a more specific destination is available. Never label a draft as published or an unverified integration as live.

## 4. Component patterns

- **Primary button:** accent fill, white text, clear focus ring; one dominant primary action per region.
- **Secondary button:** surface fill, ink text, border; no competing saturated fill.
- **Links:** accent color plus persistent underline in long-form content; hover is not the only affordance.
- **Cards:** white surface, 1px border, 16px radius, consistent padding; avoid decorative badges.
- **Tags:** subtle surface + ink; use status colors only for actual status.
- **Status:** text label plus icon or shape; never color-only.
- **Tables:** clear header, row separators, horizontal scroll on narrow screens; do not truncate critical values.
- **Forms:** visible labels, useful errors, keyboard focus, and persistent success/error text.

## 5. Accessibility gate

- Normal text contrast ≥ 4.5:1; large text ≥ 3:1; meaningful UI boundaries and focus indicators ≥ 3:1 against adjacent colors.
- All controls keyboard operable with visible focus.
- Do not remove browser focus without an equivalent replacement.
- Inputs have persistent labels; errors are associated with their fields and described in text.
- Respect zoom/reflow and reduced-motion preferences.
- Verify contrast on the final component state, not from palette values alone.

## 6. Surface drift audit

This matrix records the limits of the current inspection. A merged source change or successful workflow does not prove a live deployment or rendered accessibility.

| Surface | Verified status | Still unverified |
|---|---|---|
| Portfolio React site | The connected browser rendered the portfolio title, hero, selected work, and footer. The footer links back to GitHub, LinkedIn, and X. public/index.html declares the Firebase canonical URL, author, Open Graph/Twitter metadata, and logo.jpg social image; src/data/portfolioData.js contains the same social/profile destinations. | Browser rendering was observed, but HTTP status, deployed Git commit parity, OG image fetch/crop, route coverage, and rendered contrast/focus states are unverified. The visible hero/footer copy remains the older wording; portfolio PR #22 is closed unmerged and is not deployed evidence. |
| Possibility Explorer | Repository README documents provider choices, authentication boundaries, quotas, and account-side setup; supplied hosted URL: https://possibility-explorer.streamlit.app/. | Live response, deployed commit parity, and rendered keyboard/mobile/reflow behavior are unverified. |
| Research Intelligence dashboard | dashboard/app.py contains the shared semantic palette, typography, focus treatment, mobile layout, and reduced-motion rules; repository README links https://research-intelligence-lab.streamlit.app/. | Live response, deployed commit parity, and rendered WCAG AA states are unverified. |
| Agentic AI Control Centre | Supplied hosted URL: https://agentic-ai-simulator.streamlit.app/. The accessible repository showcase describes a separate browser-only synthetic CRM simulator. | The Streamlit URL has not been mapped to a specific source entry point or release; no code-to-site parity claim is made. |
| LLM Provider Resilience Lab | Supplied hosted URL: https://llm-provider-resilience-lab.streamlit.app/. The repository README describes offline adapters and fake-transport evaluation. | The Streamlit URL has not been mapped to a specific source entry point or release; live-provider behavior is not established. |
| GitHub profile README | The connected browser rendered the four-pillar profile and a portfolio link; PR #39 contains the corrected runnable command and current replay reference, with CI and Security passing. | Browser-rendered profile content and the GitHub API README response differ. Account-level Bio, Website, and social-profile fields were blank in the profile editor snapshot; social-preview rendering/crop/contrast remain unverified. |
| GitHub Pages publisher | Dashboard style and publishing-guidance changes in [PR #146](https://github.com/Hrithikesh-Computer/github-research-visibility/pull/146) are merged. The profile page links the project path https://hrithikesh-computer.github.io/github-research-visibility/. | The root URL and project path resisted live retrieval; generated Pages output, deployed revision, and visual review remain unverified. |
| Production AI, LLM API Resilience, Research Prerequisites, Hard Problems / Pólya | Technical documentation retains product-specific scope and evidence boundaries. | Visual consistency across every Markdown page has not been audited. |
| GitHub Research Visibility | Static dashboard styling and authoring guidance changes are merged; publishing remains review-gated. | Deployed dashboard revision and rendered accessibility states. |
| Research Intelligence application | Dashboard theme work has automated checks. | CLI/config/docs consistency and live rendering. |
| Portfolio backend | Backend-only repository; no user-facing visual surface is asserted. | README copy and metadata review. |
| LinkedIn and X | Destinations are linked from the profile. | Current profile fields and post rendering have not been inspected; no publishing is implied. |
| Private state and resilience repositories | No private operational state is included in the public profile claims. | Private-surface visual review is outside this audit. |

## 7. Safe adoption plan

### Pass A — non-destructive

1. Add the canonical token file to each UI surface and map existing variables to semantic aliases.
2. Replace hard-coded colors only where the existing role is unambiguous.
3. Align headings, captions, button labels, status wording, and link labels.
4. Keep current information architecture, workflows, permissions, forms, and data behavior.
5. Keep product-specific names and technical terms.

### Pass B — review required

- Hero composition, navigation restructuring, card-grid changes, animation, responsive layout changes, and component replacement.
- Any change to access gates, authentication, publishing approvals, data visibility, analytics, or contact behavior.
- Any social post/profile edit or public deployment.

### Shared configuration plan

- Keep `brand/tokens.css` as the canonical, framework-neutral source.
- React: import tokens once in the app entry stylesheet; use semantic CSS variables. Do not add Tailwind solely for theme alignment.
- Streamlit: mirror the semantic variables in a small local CSS block or `.streamlit/config.toml`; keep the token names and values identical.
- Markdown/MDX: use the same heading order, CTA vocabulary, evidence labels, and status semantics.
- If a future multi-app package is justified, generate CSS variables and Tailwind theme values from one versioned token source. Do not introduce a new build tool/package manager into existing apps just to share a small palette.

## 8. Pull request checklist

- [ ] Token names/values match `brand/tokens.css`; no unexplained raw color literals added.
- [ ] Existing feature behavior, access control, data flow, URLs, and publishing gates are unchanged.
- [ ] No unsupported metrics, performance claims, customer outcomes, or credentials were added.
- [ ] Text/background contrast checked for default, hover, focus, disabled, success, warning, and error states.
- [ ] Keyboard navigation and visible focus checked.
- [ ] Reduced-motion preference respected.
- [ ] Mobile/reflow and 200% zoom checked.
- [ ] Screenshots reviewed at desktop and mobile widths.
- [ ] Tests/build/lint pass; CI result is tied to the proposed commit.
- [ ] Any structural UI rewrite is separated into its own PR and called out as a behavior-risk review.


## Current implementation status

The canonical specification and token source were merged in [PR #29](https://github.com/Hrithikesh-Computer/Hrithikesh-Computer/pull/29). The private-repository profile link was corrected in [PR #28](https://github.com/Hrithikesh-Computer/Hrithikesh-Computer/pull/28).

**Merged theme-alignment PRs:**
- React portfolio base theme (merged).
- Possibility Explorer (merged).
- Research Intelligence dashboard (merged).
- [Research Prerequisites documentation](https://github.com/Hrithikesh-Computer/research-prerequisites/pull/8).
- [Hard Problems / Pólya documentation](https://github.com/Hrithikesh-Computer/hard-problems-polya/pull/39).
- [Median study documentation](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/pull/11).
- Portfolio backend documentation — merged.
- Production AI documentation — merged.
- LLM API Resilience documentation — merged.

**Open follow-up work (checked 2026-12-25):**
- Firebase Hosting workflow modernization remains open in [PR #24](https://github.com/Hrithikesh-Computer/my-portfolio-website/pull/24). It pins Node-24-compatible GitHub Actions while retaining the Node 22 application runtime; preview run [#43](https://github.com/Hrithikesh-Computer/my-portfolio-website/actions/runs/51795655340) failed. The job log was unavailable from the connected GitHub API, so the failure cause is not asserted. No live deployment is established.
- The [GitHub Pages dashboard, editorial voice, media palette and CI drift guard](https://github.com/Hrithikesh-Computer/github-research-visibility/pull/146) change merged on 2026-12-25. Generated Pages output still needs visual review.
- Research Intelligence code-ownership PR [#85](https://github.com/Hrithikesh-Computer/research-intelligence/pull/85) remains open. Its latest dependency-audit, Python-security, and test runs failed; readable job logs were unavailable, so the cause and fix are unverified.
- Profile PR [#39](https://github.com/Hrithikesh-Computer/Hrithikesh-Computer/pull/39) has passing CI and Security checks. Agentic AI PR [#59](https://github.com/Hrithikesh-Computer/production-agentic-ai/pull/59) has passing replay and Security checks, with CI still running at the latest retrieval. LLM Resilience PR [#30](https://github.com/Hrithikesh-Computer/llm-api-resilience/pull/30) has a passing Security check.

Merged code and successful CI do not by themselves mean that Firebase Hosting or GitHub Pages has been deployed to production. Review the generated Pages output and complete rendered WCAG AA checks before treating the visual pass as finished.

The remaining account-level work (GitHub bio/pins/repository metadata, LinkedIn and X profile fields, and production deployment) requires account permissions or an explicit external publishing step not available through the current GitHub connection.


## 9. Post-launch link and release verification snapshot

Checked 2026-12-25 using the connected GitHub repository API, available browser tabs, and live URL retrieval. This is a source/evidence snapshot, not a claim that every destination is live.

| Surface | Source evidence | Live status |
|---|---|---|
| Portfolio | Browser tab rendered the site title and page content. Firebase Console showed current Hosting release hash 84ea95 at 25/12/2026 17:39; source index.html declares canonical URL, author, OG/Twitter metadata, favicon, and OG image. | HTTP status and mapping from release hash 84ea95 to a Git commit are unknown. Firebase Console lists custom domain ritikesh-portfolio.com as Needs setup; DNS verification/configuration is an external approval gate. |
| Research Intelligence | research-intelligence/README.md links the Streamlit workspace; dashboard/app.py contains semantic theme tokens and responsive/focus/reduced-motion rules. | Streamlit URL could not be retrieved; HTTP status and deployed commit are unknown. |
| Agentic AI Control Centre | URL was supplied in the audit request. Repository docs/SHOWCASE.md documents local deterministic demos and a browser-only synthetic simulator. | No verified mapping from the supplied Streamlit URL to the repository entry point or commit. |
| LLM Provider Resilience Lab | URL was supplied in the audit request. Repository README documents offline fake-transport tests and explicitly excludes live provider verification. | No verified mapping from the supplied Streamlit URL to the repository entry point or commit. |
| Possibility Explorer | Repository README documents provider quota/auth boundaries; URL was supplied in the audit request. | Streamlit URL could not be retrieved; HTTP status and deployed commit are unknown. |
| GitHub Pages | Profile page links the project path under github-research-visibility; PR #146 is merged. | Both root and project URL retrieval attempts were inaccessible; no HTTP status or deployment parity established. |
| GitHub profile | Public profile page was readable and rendered the expanded four-pillar profile. | Readable. Account-level bio/pin fields and social-preview rendering remain separate checks. |

The live reader could not retrieve the Firebase or Streamlit URLs, while the connected browser did render the portfolio and showed Streamlit app-management shells rather than app content. No HTTP status or redirect chain was obtained; reader inaccessibility is not a 404 determination. No URL has been called broken solely on that basis.

### Next experiment backlog

1. Retrieve each hosted page in a normal browser session; record final URL, HTTP response, title, canonical URL, OG image response, and visible build/revision identifier where available.
2. Compare each hosted page against its exact source commit; capture desktop/mobile screenshots and verify keyboard focus, 200% zoom, reduced motion, and contrast in rendered states.
3. For Streamlit apps, test cold-start behavior and provider-specific rate-limit/error states using non-sensitive test data; do not publish performance or uptime metrics without repeated measurements.
4. For Firebase, inspect the failed preview run logs in GitHub Actions and rerun only after the root cause is understood. Do not deploy or change Firebase secrets from this documentation pass.
5. Reconcile main with open PRs #39, #59, and #30 after human review; do not treat staged PR changes as default-branch changes.
6. Cut releases only after source changes are merged, version policy is confirmed, changelogs are diff-grounded, and release tooling is available. The current GitHub connector exposes no create-release or create-tag action.
7. Prune only branches proven merged, closed, and no longer needed, after explicit confirmation; do not delete branches during this pass.