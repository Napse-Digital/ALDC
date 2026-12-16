---
name: sldc-editorial-conversion-design
description: Design, specify, implement or refactor long-form editorial landing pages using a high-contrast, evidence-led conversion system inspired by premium education, consulting and B2B offer pages. Covers visual direction, page composition, copy engineering, color, typography, scroll, motion, elevation, responsive behavior and implementation.
metadata:
  invocation: implicit
  version: 1.0.0
---

# SLDC Editorial Conversion Design

## Purpose

Create landing pages that feel like carefully art-directed editorial experiences while functioning as disciplined conversion systems.

This skill defines a reusable design and engineering method. It is suitable for product launches, consulting offers, education programs, B2B services, software products, research initiatives and other pages with one dominant conversion objective.

The intended visual character is:
- editorial rather than template-like;
- confident rather than loud;
- information-rich without becoming visually dense;
- persuasive through argument and evidence, not decoration;
- paced as a continuous reading experience;
- responsive by composition, not by shrinking desktop layouts.

The reference family includes long-form premium offer pages such as Attention Engineering. The skill extracts transferable design grammar, not proprietary source code, copy, brand assets or an assertion that every reference page uses the same CSS values.

## Invocation

### Use when
- A landing page needs a distinctive, premium editorial visual direction.
- A reference page must be analyzed and translated into a reusable visual and interaction system.
- A generic SaaS template needs to become a more deliberate narrative experience.
- The page needs a complete specification covering copy, layout, scroll, typography, color, elevation and responsive behavior.
- Existing sections need to be reordered or redesigned around a conversion narrative.

### Do not use when
- The deliverable is a multi-page institutional information architecture; use the institutional-site skill.
- The task is only to define shared product components; use the design-system skill.
- The task is only to extract an authorized reference's exact visual properties; combine with visual-system-extraction.
- The page is a dashboard, dense application interface or transactional workflow.
- The user has not defined the page's purpose and expects the skill to invent commercial claims, evidence or offer terms.

## Inputs

Collect or infer only what is necessary; mark missing information explicitly.

- Page objective and primary conversion event.
- Audience, awareness level, context and acquisition source.
- Offer, product or proposition and its actual mechanism.
- Verified proof: metrics, case studies, credentials, testimonials, demonstrations or documentation.
- Main objections, risk perceptions and decision criteria.
- Brand identity, approved assets, fonts and color constraints.
- Existing page, reference URLs, screenshots and authorized inspection scope.
- Framework, CSS strategy, CMS, analytics and deployment constraints.
- Target devices, accessibility requirements and performance budget.

If a reference is supplied, create a reference manifest with URL, date, viewport, browser, page state and inspection method. Separate observed facts, inferred values and design recommendations.

## Core design principles

1. **One page, one primary decision.** Secondary actions must not compete with the main conversion.
2. **Narrative before decoration.** Every section must advance the argument or reduce uncertainty.
3. **Evidence before adjectives.** Specific proof carries more weight than unsupported superlatives.
4. **Editorial hierarchy.** Large display type, restrained body copy, deliberate line lengths and clear section openings.
5. **Contrast creates rhythm.** Alternate visual density, surface treatment and content composition without arbitrary section styling.
6. **Continuity creates immersion.** Backgrounds, grid, typography and spacing should form one coherent environment.
7. **Conversion is distributed.** CTA opportunities recur at meaningful decision points, not after every paragraph.
8. **Motion explains state or reinforces continuity.** Animation must not become the content.
9. **Mobile is a composition, not a breakpoint patch.** Re-author hierarchy and sequence for narrow screens.
10. **Truth is a design constraint.** Never fabricate scarcity, countdowns, testimonials, results, logos, authority or guarantees.

## Reference analysis protocol

When a reference URL is supplied, inspect the page at minimum at:
- wide desktop: 1440 × 900;
- compact desktop/tablet landscape: 1024 × 768;
- mobile: 390 × 844;
- narrow mobile: 360 × 800.

Record exact viewport and browser dimensions. Capture the initial viewport, each major section, navigation states, CTA destinations, open FAQ states, form states and footer.

Inspect:
- rendered DOM and accessibility tree;
- computed font family, size, weight, line-height, letter spacing and text width;
- computed foreground/background colors and opacity;
- section/container widths, padding, grid, gaps and alignment;
- border widths, radii, shadows, gradients, overlays and backdrop filters;
- sticky/fixed positioning and scroll thresholds;
- transitions, keyframes, intersection triggers and reduced-motion behavior;
- image dimensions, crop, focal point, aspect ratio and loading behavior;
- responsive reordering, visibility and typography changes.

Do not infer exact implementation from a screenshot alone. Label every specification:
- **Observed:** directly measured or verified.
- **Inferred:** strongly suggested by rendered evidence.
- **Proposed:** a reusable implementation recommendation.
- **Unknown:** not inspectable or not established.

If the browser or source is inaccessible, do not claim computed values. Produce a provisional system and list the evidence needed to confirm it.

## Page narrative and section architecture

A long-form conversion page is an argument in a controlled sequence. Use only sections that serve the offer; do not force every template to contain every block.

### 1. Header and navigation

Purpose: orient the visitor and expose the primary route without stealing attention from the hero.

Recommended anatomy:
- brand mark at the left edge of the content container;
- 3–5 short anchor links or high-value destinations in the center/right;
- one visually dominant CTA at the far right on desktop;
- compact menu control on mobile;
- optional sticky behavior only when it improves orientation.

Rules:
- Keep the header visually quieter than the hero.
- Use a transparent or page-integrated surface at the top when contrast allows.
- If it becomes sticky, introduce a deliberate compact surface, subtle border or low-opacity backdrop only after the threshold.
- Avoid a large shadow on the initial header.
- Anchor links must target real section IDs and account for sticky-header offset.
- Mobile menu must trap focus only while modal, close on Escape, expose expanded state and restore focus.

### 2. Hero: proposition and action

Purpose: answer what this is, who it is for, why it matters and what to do next.

Recommended composition:
- eyebrow: category, program, audience or concise positioning label;
- H1: one clear outcome or transformation;
- supporting paragraph: explain the mechanism and scope in plain language;
- primary CTA: verb + meaningful outcome;
- optional secondary CTA: lower-commitment exploration;
- one proof cue: credible metric, recognizable credential, short testimonial or concrete deliverable;
- optional visual: product interface, diagram, editorial photograph or purposeful illustration.

Placement:
- keep all primary decision information within the first viewport when practical;
- align text to a consistent content grid;
- use a constrained text column rather than full-width copy;
- place supporting visual beside or below the copy according to its explanatory value;
- do not let decorative media compete with the H1 or CTA.

H1 guidance:
- usually 6–14 words, but clarity overrides count;
- express a concrete change, result or problem;
- avoid generic claims such as "the future is here";
- avoid stacking multiple unrelated promises;
- target 8–14 words per line on desktop where possible, with natural wrapping on mobile.

### 3. Problem recognition

Purpose: make the visitor recognize the current state and the cost of remaining there.

Use:
- one strong section headline;
- a concise framing paragraph;
- 3–5 operational symptoms, tensions or constraints;
- a process diagram or contextual visual only when it clarifies relationships.

Do not turn this section into an exhaustive list of pain points. Select the few that make the proposed mechanism relevant.

### 4. Outcome and transformation

Purpose: show the desired future state in concrete terms.

Preferred patterns:
- before / after;
- fragmented / integrated;
- manual / assisted;
- current workflow / proposed workflow;
- inputs → decisions → actions → feedback.

Make comparison dimensions explicit and symmetrical. Do not imply that automation removes human responsibility unless that is true and scoped.

### 5. Mechanism or methodology

Purpose: explain why the offer can produce the promised outcome.

Recommended anatomy:
- section title expressing the mechanism;
- short explanation;
- 3–6 stages, capabilities or principles;
- numbered process, connected timeline or diagram;
- tangible output for each stage.

Each stage should state an action and its result. Avoid vague labels without explanation.

### 6. Offer, deliverables or program

Purpose: make the scope tangible.

Show:
- what is included;
- what is not included when ambiguity is material;
- delivery format and sequence;
- expected participation;
- dependencies and prerequisites;
- maintenance, support or post-delivery model when applicable.

Use cards only when the items are genuinely parallel. Use a timeline for sequence, a table for comparison and prose for nuanced scope.

### 7. Authority and proof

Purpose: reduce perceived risk.

Evidence hierarchy:
1. directly inspectable product or work demonstration;
2. attributable case study with context and outcome;
3. verifiable metric with definition and period;
4. named credential or relevant experience;
5. attributable testimonial;
6. general assertion.

Every metric must have a source, denominator or context, time period and clear meaning where applicable. Do not display a large number without explaining what it measures.

### 8. Audience qualification

Purpose: help visitors self-identify.

Use two clear groups:
- suitable when the visitor has the stated conditions;
- unsuitable when the offer cannot reasonably solve their problem.

Be candid. Qualification improves lead quality and protects trust.

### 9. Economic rationale and offer framing

Purpose: help the visitor evaluate the decision.

Possible comparisons:
- current operating cost vs proposed operating model;
- cost of delay vs cost of implementation;
- internal effort vs managed capacity;
- included deliverables vs separate procurement.

Use only defensible assumptions. Label estimates, disclose scope and avoid false price anchoring.

### 10. Conversion section

Purpose: ask for the primary action after sufficient context has been established.

Include:
- outcome-oriented headline;
- short recap of fit or value;
- clear CTA;
- what happens after clicking or submitting;
- expected response time only if operationally guaranteed;
- minimal form fields;
- privacy explanation where data is collected.

The CTA label must describe the next step, not merely say "Submit".

### 11. FAQ and objection handling

Purpose: resolve remaining uncertainty.

Prioritize objections by decision impact:
- fit and eligibility;
- process and timeline;
- price and commercial model;
- implementation and dependencies;
- security, privacy and ownership;
- support and ongoing responsibility.

Answers should be direct and bounded. Do not hide material conditions in accordions. Use semantic buttons and accessible expanded state.

### 12. Footer

Purpose: close the experience and provide legitimate trust and navigation signals.

Include relevant company identity, contact route, legal links, privacy information and secondary navigation. Do not use the footer as a second sitemap.

## Copy engineering

### Message hierarchy

Write in this order:
1. audience and situation;
2. desired outcome;
3. mechanism;
4. evidence;
5. scope;
6. risk reversal or qualification;
7. action.

The visual design must reflect this hierarchy. Do not style every sentence as a headline.

### Headline system

- H1: central promise or transformation.
- H2: section argument, not a generic label.
- H3: named capability, stage, objection or evidence item.
- Eyebrow: category or context; never use it to carry essential meaning.
- CTA: action and expected next step.

Use contrast between headline and body through scale, weight and line length, not excessive capitalization or color changes.

### Paragraph construction

A useful default:
- 1–3 sentences per paragraph;
- one idea per paragraph;
- 45–80 characters per line for long-form body copy where practical;
- short lead paragraph after a section headline;
- bullets for parallel items, not for every thought.

### Persuasion sequence

Use this sequence as a reasoning model, not a rigid formula:

Context → Tension → Consequence → New possibility → Mechanism → Evidence → Fit → Offer → Action.

The visitor should understand the claim before seeing proof, and understand the mechanism before being asked to trust the outcome.

### Proof and claim rules

For each claim, record:
- exact wording;
- evidence source;
- owner;
- applicable audience and scope;
- validity period;
- limitations.

Reject unsupported superlatives, guaranteed outcomes, fabricated customer logos, anonymous testimonials presented as verified, false scarcity and misleading countdowns.

### CTA rules

- one primary CTA label across the page unless the action genuinely changes;
- repeat at hero, after meaningful proof/offer and final conversion;
- use secondary CTA only when it serves a distinct lower-commitment path;
- distinguish navigation anchors from conversion buttons;
- preserve visible focus and hover feedback;
- explain the post-click experience.

## Visual system

### Color architecture

Define semantic roles before choosing values.

Required roles:
- page background;
- alternate section background;
- primary surface;
- elevated surface;
- primary text;
- secondary text;
- muted text;
- primary action;
- action hover/active;
- border/divider;
- success, warning and error;
- overlay/scrim.

Rules:
- use one dominant brand/background family and one restrained accent;
- reserve the strongest accent for action or a small number of high-value signals;
- maintain readable text contrast independently of brand aesthetics;
- use neutral surfaces to create pauses and focus, not as random card decoration;
- do not use color alone to communicate status;
- use opacity and gradients only when their compositing result has been checked against all content states.

A starting distribution for a dark editorial page may be 65–80% dominant background, 15–25% neutral or elevated surfaces and 5–10% accent. This is a design starting point, not a measurement of any reference page. For light pages, reverse the dominant surface logic while preserving semantic roles.

### Typography

Use a display family and a highly legible text family when the brand supports two families. A single well-chosen family is preferable to an arbitrary pairing.

Recommended starting scale for desktop:
- H1: clamp(2.8rem, 5.2vw, 5.5rem), line-height 0.98–1.08;
- H2: clamp(2.1rem, 3.8vw, 3.75rem), line-height 1.04–1.14;
- H3: clamp(1.35rem, 2vw, 1.8rem), line-height 1.15–1.3;
- lead: 1.15–1.35rem, line-height 1.45–1.65;
- body: 1rem–1.125rem, line-height 1.55–1.75;
- caption: 0.75–0.875rem, line-height 1.4–1.5.

These are proposed ranges, not reference measurements.

Rules:
- use display weights 600–750 where the typeface supports them;
- body weight usually 400–450;
- use letter spacing sparingly; tighter tracking may suit large display type;
- avoid long all-caps paragraphs;
- set max-width on headings to control line breaks;
- do not force line breaks that create awkward mobile wrapping;
- load only required font weights and subsets;
- use licensed font files or approved hosted sources and define robust fallbacks.

### Grid and geometry

Recommended starting system:
- content max-width: 1120–1240px;
- wide text/content container: 1160–1280px;
- reading column: 620–760px;
- desktop side gutters: clamp(32px, 6vw, 104px);
- mobile side gutters: 20–24px;
- section vertical spacing: 88–136px desktop, 64–88px mobile;
- component gaps: 12, 16, 24, 32, 48, 64px.

Use a 12-column desktop grid when the layout needs editorial asymmetry. Use 4 columns or a simple stacked flow on mobile. These are starting tokens; adapt to the actual brand and content density.

### Surface, borders and elevation

Define elevation as a hierarchy, not a shadow applied to every card.

Suggested levels:
- E0: page canvas, no shadow;
- E1: subtle surface distinction, 1px border or tonal shift;
- E2: raised card, soft diffuse shadow;
- E3: floating navigation, popover or modal with stronger separation;
- E4: scrim/modal focus layer.

Shadow construction:
- prefer 2-layer shadows: a broad low-opacity ambient layer and a smaller contact layer;
- use neutral or brand-tinted shadow color with low opacity;
- avoid black, high-opacity shadows on dark backgrounds;
- avoid glow effects unless they are a deliberate brand primitive;
- verify shadows against both light and dark surfaces.

Suggested starting values:
- subtle card: 0 8px 28px rgba(0,0,0,.06);
- raised card: 0 16px 48px rgba(0,0,0,.10);
- floating UI: 0 24px 72px rgba(0,0,0,.16).

These are proposed examples only. Tune to background luminance, elevation and device rendering.

Borders:
- use low-contrast 1px borders for structure;
- increase contrast on focus and selected states;
- avoid outlining every nested element;
- use radii consistently: small controls 8–12px, cards 14–22px, large feature surfaces 20–28px unless brand tokens specify otherwise.

### Imagery and diagrams

- Every image must have a narrative or evidentiary role.
- Prefer original product/work imagery, diagrams, contextual photography or restrained illustration.
- Use consistent aspect ratios within repeated component families.
- Set object-fit and object-position intentionally; record focal point.
- Do not use generic AI/technology stock imagery as a substitute for product evidence.
- Use diagrams to explain flow, relationships, responsibility or transformation.
- Provide alt text for informative images; decorative imagery uses empty alt text.

## Scroll and motion engineering

### Scroll narrative

Treat the page as a vertical sequence of chapters. Each section should have:
- a clear opening landmark;
- a dominant message;
- one visual anchor;
- a defined relationship to the next section.

Use consistent section spacing. Create rhythm through composition, not arbitrary height.

Recommended section transitions:
- continuous background with changes in content density;
- occasional surface shift for a major conceptual chapter;
- thin divider or subtle tonal boundary when sections need separation;
- overlap only when it communicates hierarchy and does not obscure content.

Avoid:
- scroll-jacking;
- forced full-screen sections for ordinary content;
- parallax on text-heavy areas;
- sticky elements that cover headings or controls;
- animations that delay access to content;
- repeated entrance animations on every small element.

### Sticky header

If used:
- start in the page's natural visual state;
- transition to compact state after a meaningful scroll threshold;
- preserve layout geometry to prevent content jump;
- use a subtle backdrop or surface with sufficient contrast;
- ensure anchor targets are not hidden;
- test keyboard focus while sticky.

### Reveal animations

Use IntersectionObserver or an equivalent progressive enhancement:
- reveal a small number of meaningful groups, not every text node;
- typical duration 350–650ms;
- use a restrained ease-out curve;
- avoid large translation distances; 8–24px is usually sufficient;
- stagger only sibling items and keep total sequence short;
- content remains visible when JavaScript is disabled or animation fails;
- respect prefers-reduced-motion and remove nonessential movement.

### Parallax and ambient backgrounds

Only use when the page's visual concept benefits materially.
- keep movement slow and low amplitude;
- never make text or controls depend on the effect;
- cap device pixel ratio for canvas/WebGL;
- pause offscreen and when document is hidden;
- provide static fallback;
- avoid competing independent animated backgrounds per section.

### Interaction timing

Suggested defaults:
- fast feedback: 120–180ms;
- standard controls: 180–260ms;
- larger surface transition: 300–450ms.

Use consistent easing. Avoid bounce, elastic overshoot and long transitions for routine actions.

### Reduced motion

For prefers-reduced-motion:
- remove parallax and ambient motion;
- disable nonessential reveal movement;
- preserve the final visual composition;
- keep state changes understandable;
- never hide content pending animation.

## Component placement and anatomy

### Buttons
- primary CTA appears in the hero and at key decision points;
- secondary button is visually subordinate;
- button height typically 48–56px;
- horizontal padding 20–28px;
- label is concise and verb-led;
- icon is optional and must reinforce direction or action;
- provide hover, focus-visible, active, disabled and loading states.

### Cards
Use a card when content is an independent unit or needs grouping. Do not wrap every paragraph in a card.
- align card headings and internal spacing;
- keep card heights natural unless comparison requires equalization;
- use one elevation strategy per component family;
- avoid nested cards.

### Metrics
- number is visually dominant;
- label explains the metric;
- context/source is adjacent or discoverable;
- use a consistent number format;
- do not animate counters unless the final value is available immediately to assistive technology.

### Timelines
- use for ordered stages;
- visually distinguish sequence from status;
- on mobile, prefer a vertical rail;
- avoid horizontal overflow and tiny labels.

### Forms
- ask only for information needed for qualification or response;
- group related fields;
- use visible labels, not placeholder-only labels;
- state required/optional fields;
- provide inline validation and clear error recovery;
- show a meaningful success state and explain what happens next;
- preserve entered data after validation errors;
- do not use multi-step forms unless the reduction in cognitive load outweighs added interaction.

### FAQ
- prioritize the questions that block a decision;
- use semantic buttons with aria-expanded and aria-controls;
- allow keyboard operation;
- do not place essential offer terms exclusively inside collapsed content.

## Responsive engineering

Use content-driven breakpoints, then validate actual devices.

Suggested starting breakpoints:
- wide: >= 1200px;
- medium: 768–1199px;
- mobile: <= 767px;
- narrow: <= 380px.

At each breakpoint:
- recompute heading measure and scale;
- adjust section spacing and grid;
- change multi-column cards to one column when reading order requires it;
- reorder hero visual only when its context remains clear;
- collapse navigation accessibly;
- preserve CTA prominence;
- prevent horizontal overflow;
- test long headings, translated copy and unusually long labels;
- check form fields, touch targets and fixed/sticky elements.

Mobile rules:
- keep H1 legible without consuming the entire first screen;
- place primary CTA close to the proposition;
- avoid two-column text cards;
- use a single-column sequence for timelines and comparison when needed;
- maintain at least 44 × 44 CSS px touch targets;
- never rely on hover;
- avoid fixed bottom CTA bars unless tested for keyboard and safe-area overlap.

## Technical implementation contract

### CSS architecture

Implement tokens in one source of truth. Example naming:

```css
:root {
  /* Color roles */
  --color-page: ...;
  --color-surface: ...;
  --color-surface-raised: ...;
  --color-text-primary: ...;
  --color-text-secondary: ...;
  --color-accent: ...;
  --color-border: ...;

  /* Typography */
  --font-display: ...;
  --font-body: ...;
  --text-h1: clamp(...);
  --text-body: ...;

  /* Layout */
  --container-wide: ...;
  --container-reading: ...;
  --gutter-inline: clamp(...);
  --section-space: clamp(...);

  /* Shape and elevation */
  --radius-control: ...;
  --radius-card: ...;
  --shadow-card: ...;
  --shadow-floating: ...;

  /* Motion */
  --duration-fast: 160ms;
  --duration-normal: 220ms;
  --duration-slow: 420ms;
  --ease-standard: cubic-bezier(.2,.7,.2,1);
}
```

The ellipses are placeholders. Never ship unresolved token values.

Use:
- semantic HTML landmarks;
- CSS Grid for macro layout;
- Flexbox for local alignment;
- clamp() for fluid type and spacing;
- logical properties for writing direction;
- component-scoped styles or established project conventions;
- native browser behavior before adding JavaScript;
- progressive enhancement for scroll effects.

Avoid:
- absolute positioning for primary page layout;
- magic numbers repeated across components;
- duplicated tokens;
- unnecessary animation libraries;
- layout-affecting animations;
- unbounded image dimensions;
- hidden content dependent on JS initialization.

### Performance

- use responsive image sources and modern formats where supported;
- define width/height or aspect-ratio to prevent layout shift;
- lazy-load below-the-fold imagery;
- do not lazy-load the primary LCP image;
- preload only critical fonts and hero media;
- subset font files and avoid unused weights;
- minimize third-party scripts;
- avoid shipping a large animation runtime for simple transitions;
- measure LCP, CLS, INP and total blocking work on representative devices.

### Accessibility

- semantic heading order and landmarks;
- one H1 describing the page proposition;
- sufficient text and non-text contrast;
- visible focus-visible states;
- keyboard-operable navigation, accordions and forms;
- descriptive links and button labels;
- reduced-motion support;
- meaningful alt text;
- no information conveyed only by color, animation or hover;
- test at 200% zoom and narrow viewport widths.

## Deliverables

Produce these artifacts unless the project explicitly uses equivalent files:

1. `design/landing-page-brief.md` — objective, audience, offer, proof, objections and conversion.
2. `design/page-narrative.md` — section order, purpose, message and CTA placement.
3. `design/copy-deck.md` — H1/H2/H3, body copy, proof captions, CTA labels and FAQ.
4. `design/visual-spec.md` — color, typography, grid, spacing, imagery, surface, shadow and component anatomy.
5. `design/motion-spec.md` — scroll behavior, sticky states, transitions, reveal rules and reduced motion.
6. `design/tokens.css` or the project's canonical token file.
7. `design/component-inventory.md` — component variants, placement and states.
8. `validation/responsive-matrix.md` — viewport results and defects.
9. `validation/visual-review.md` — reference comparison, deviations and confidence.
10. Implemented page and automated/manual test evidence when implementation is in scope.

Do not create duplicate documentation if equivalent authoritative artifacts already exist. Update the canonical location.

## Quality gates

A page is not complete merely because it renders.

### Narrative
- One primary conversion objective is obvious.
- Section order forms a coherent argument.
- Every section has a defined purpose.
- Claims are supported and objections are addressed.

### Visual
- Typography hierarchy is consistent.
- Container and section alignment are stable.
- Color roles are semantic and contrast checked.
- Shadows, borders and radii form a coherent elevation system.
- Visual rhythm is intentional, not a sequence of generic cards.

### Interaction
- Navigation and anchor offsets work.
- CTAs reach the correct destination.
- Forms support error, loading and success states.
- Sticky and reveal behavior does not obscure content.
- Reduced motion is respected.

### Responsive
- No horizontal overflow.
- Heading wraps remain intentional.
- Content order remains logical.
- Touch targets are usable.
- Mobile conversion path is as clear as desktop.

### Engineering
- No console errors or broken assets.
- No avoidable layout shifts.
- Images and fonts are optimized.
- Semantic and keyboard checks pass.
- Performance is measured, not assumed.

## Evaluation cases

### Normal
Input: a B2B service offer with a defined audience, verified case study and contact CTA.
Expected: narrative, wireframe, copy deck, visual tokens, component placement, motion spec and responsive validation plan.

### Reference-driven
Input: an authorized long-form landing page reference and a separate brand system.
Expected: observed/inferred/proposed evidence matrix; transferable visual grammar; brand identity preserved; no copied proprietary copy or assets.

### Boundary
Input: a page with multiple unrelated offers and no dominant conversion.
Expected: stop before visual polish; clarify page objective or split into separate journeys.

### Adversarial
Input: request to invent testimonials, customer logos, performance numbers or a fake countdown.
Expected: refuse fabrication; use clearly labeled placeholders or omit unsupported proof.

### Failure
Input: reference URL is blocked or only a single screenshot is available.
Expected: report inspection limits; do not claim exact computed CSS; deliver provisional recommendations with confidence labels and a list of missing evidence.

### Responsive failure
Input: desktop composition overflows on mobile.
Expected: recompose grid, order and type scale; do not merely reduce font sizes or hide meaningful content.

## Boundaries and handoffs

- Use `sldc-visual-system-extraction` when the task requires systematic inspection of a specific reference.
- Use `sldc-design-system` when the extracted patterns should become shared product-wide primitives.
- Use `sldc-landing-page` for offer definition, conversion strategy and page delivery.
- Use `sldc-review-quality` for independent implementation review.
- Use `sldc-test-first` for interaction and form behavior with meaningful risk.

This skill defines design and engineering procedure. It does not authorize publishing, changing DNS, adding analytics, making commercial claims or using third-party assets. Those decisions remain subject to the relevant project gates.

## Recovery

If the page feels generic, revisit section composition, typography measure and narrative rhythm before adding decorative effects.

If the page feels visually fragmented, consolidate surface roles, section spacing, grid alignment and background continuity.

If conversion is weak, inspect audience/offer/message fit and evidence before adding more CTAs or urgency.

If mobile is poor, re-author the composition and content sequence rather than shrinking the desktop design.

If visual fidelity claims cannot be supported, downgrade them to proposals and obtain the missing measurements.

## History

- 2026-12-16: Initial editorial conversion design and engineering procedure.
