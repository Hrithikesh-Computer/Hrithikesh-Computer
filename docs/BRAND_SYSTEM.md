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

This matrix separates inspected evidence from items not yet inspected. Priority is the proposed remediation priority, not a measured severity score.

| Surface | Observed drift / current evidence | Priority |
|---|---|---|
| Portfolio React site | Initial audit found hard-coded palette values and inconsistent card/control radii. Semantic tokens and legacy aliases are now proposed in [PR #19](https://github.com/Hrithikesh-Computer/my-portfolio-website/pull/19); preview deployment passed, merge pending. | P1 |
| Possibility Explorer | Initial audit found a separate blue-grey accent, gradient, dark sidebar, and pill controls. Canonical light surfaces, blue accent, 10px controls and 16px cards were merged in [PR #12](https://github.com/Hrithikesh-Computer/possibility-explorer/pull/12); Python CI and Security passed. | P1 |
| Research Intelligence dashboard | Initial audit found a separate blue accent, 9px geometry and amber focus. Canonical tokens, typography, focus and geometry were merged in [PR #84](https://github.com/Hrithikesh-Computer/research-intelligence/pull/84); tests, dependency audit and security scan passed. | P1 |
| GitHub profile README | Positioning and four pillars already align with canonical verbal identity. README uses its own Markdown hierarchy and social-preview asset; image typography/colors need visual inspection before declaring aligned. | P2 |
| GitHub Pages publisher | Static dashboard styles are now inspected and aligned in [PR #146](https://github.com/Hrithikesh-Computer/github-research-visibility/pull/146). Private Research Intelligence and operational state remain excluded from the public registry. The private-repository destination was corrected in merged [PR #28](https://github.com/Hrithikesh-Computer/Hrithikesh-Computer/pull/28); the cross-repository gate is being rerun. Generated Pages output still needs visual review. | P2 |
| Production AI, LLM API Resilience, Research Prerequisites, Hard Problems / Pólya | Technical docs have distinct product scopes and evidence-first language. Visual theme and page-level typography not inspected across all Markdown/docs. Preserve technical diagrams and code formatting. | P2 |
| GitHub Research Visibility | Static dashboard uses the canonical token palette and typography; deep navigation remains an intentional dark-surface variant. Content authoring guidance and generated media colors are aligned in PR #146. Approval and publishing boundaries remain unchanged. | P2 |
| Research Intelligence application | Dashboard theme inspected; CLI/config/docs surfaces remain product-specific and should share token/copy rules, not be visually homogenized. | P2 |
| Portfolio backend | Backend-only Firebase function repository; no user-facing visual surface. Align README headings, voice and CTA language only. | P3 |
| LinkedIn and X | Public destinations known; current posts/profile rendering not inspected. Do not bulk-edit or publish without review. | P2 |
| Private state and resilience repositories | Private operational/documentation surfaces; visual audit not performed. Keep private state and sensitive data out of public brand assets. | P3 |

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
- [React portfolio base theme](https://github.com/Hrithikesh-Computer/my-portfolio-website/pull/19).
- [Possibility Explorer](https://github.com/Hrithikesh-Computer/possibility-explorer/pull/12).
- [Research Intelligence dashboard](https://github.com/Hrithikesh-Computer/research-intelligence/pull/84).
- [Research Prerequisites documentation](https://github.com/Hrithikesh-Computer/research-prerequisites/pull/8).
- [Hard Problems / Pólya documentation](https://github.com/Hrithikesh-Computer/hard-problems-polya/pull/39).
- [Median study documentation](https://github.com/Hrithikesh-Computer/median-two-sorted-arrays-polya/pull/11).
- [Portfolio backend documentation](https://github.com/Hrithikesh-Computer/my-portfolio-website-backend/pull/25).

**Open follow-up PRs:**
- [Portfolio hero tokens and CI drift guard](https://github.com/Hrithikesh-Computer/my-portfolio-website/pull/20).
- [GitHub Pages dashboard, editorial voice, media palette and CI drift guard](https://github.com/Hrithikesh-Computer/github-research-visibility/pull/146).
- [Production AI documentation](https://github.com/Hrithikesh-Computer/production-agentic-ai/pull/52).
- [LLM API Resilience documentation](https://github.com/Hrithikesh-Computer/llm-api-resilience/pull/24).

Merged code and successful CI do not by themselves mean that Firebase Hosting or GitHub Pages has been deployed to production. Review the generated Pages output and complete rendered WCAG AA checks before treating the visual pass as finished.

The remaining account-level work (GitHub bio/pins/repository metadata, LinkedIn and X profile fields, and production deployment) requires account permissions or an explicit external publishing step not available through the current GitHub connection.
