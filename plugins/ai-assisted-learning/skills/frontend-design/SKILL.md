---
name: frontend-design
description: Create distinctive, production-grade frontend interfaces with high design quality. Use this skill when the user asks to build or improve web components, pages, artifacts, dashboards, tools, posters, landing pages, HTML/CSS layouts, React components, or any existing web UI. Generates creative, polished code and avoids generic AI aesthetics.
license: Complete terms in LICENSE.txt
---

# Frontend Design

Create distinctive, production-grade frontend interfaces that feel intentionally designed for the product, audience, and content. Do not make a generic "nice" page. Commit to a clear point of view, implement real working code, and verify the result visually.

## Design contract

Before coding, infer or define:

- **Purpose:** what problem the interface solves and who uses it.
- **Surface type:** app, dashboard, tool, article, learning package, landing page, poster, portfolio, game, or component.
- **Tone:** choose a strong direction such as brutal minimalism, editorial field guide, industrial utility, luxury/refined, playful toy-like, art deco, retro-futuristic, maximalist, soft/pastel, raw/brutalist, or another domain-specific aesthetic.
- **Signature move:** the one thing someone will remember: a layout device, typographic system, interaction, visual metaphor, or data/diagram treatment.
- **Constraints:** framework, runtime, accessibility, content density, data shape, responsiveness, and available assets.

If the user provides a design system, screenshot, brand, or app context, follow it. If they do not, make a deliberate design choice and state it briefly before implementation.

## Composition rules

- Start with information architecture, not decoration. Every section needs one job.
- Build the actual usable interface as the first screen for apps, dashboards, tools, games, copilots, and workflows. Do not make a marketing landing page unless that is the task.
- Avoid "hero text in a card", generic split hero layouts, card mosaics, feature grids, pill soup, and rows of same-sized rounded rectangles.
- Use cards only for repeated items, framed tools, modals, or genuinely grouped content. Do not put cards inside cards.
- On product, object, person, portfolio, or venue pages, make the subject a first-viewport signal, not tiny nav text.
- Use visual hierarchy through scale, spacing, typography, containment, and contrast. Do not rely on badges and gradients to create structure.
- For dense tools and operational apps, prefer calm, scannable layouts over decorative marketing composition.

## Typography

- Avoid default-looking stacks and overused choices: Arial, Roboto, Inter, system UI defaults, and repeated Space Grotesk-style aesthetics.
- Pick characterful typography that fits the domain. Pair a distinctive display face with a readable body face when available.
- Do not scale font size directly with viewport width. Use responsive layout, line length, and clamp only when needed to prevent overflow.
- Letter spacing should usually be 0; avoid negative tracking.
- Ensure button labels, table cells, cards, and narrow panels do not overflow at mobile or desktop widths.

## Color and texture

- Commit to a cohesive palette with a clear dominant mood and sharp accents.
- Avoid overused purple/blue gradients, one-note monochrome palettes, beige-only dashboards, generic dark-slate SaaS themes, and decorative gradient blobs.
- Use CSS variables for reusable color, spacing, shadow, and typography decisions.
- Background detail should carry the concept: paper grain for field guides, blueprint grids for architecture, instrument panels for technical tools, editorial whitespace for essays, etc.
- Decorative texture is not enough. Imagery, diagrams, and visual atmosphere must support the content or workflow.

## Imagery and diagrams

- Use real or generated bitmap images when they clarify the subject, product, place, object, state, gameplay, or concept. Do not rely on dark blurred stock-like atmospherics.
- For architecture, workflows, systems, APIs, agents, dependencies, timelines, and process maps, prefer a diagram or HTML visualization over prose.
- Embed important diagrams/images directly in the page when possible; do not leave them as dangling links.
- Add useful alt text. Explain what to notice near complex visuals.
- Reject images or diagrams with illegible labels, invented details, misleading hierarchy, or decorative clutter.

## Interaction and motion

- Use motion deliberately: page-load choreography, state transitions, hover affordances, progressive reveal, or tool feedback.
- Prefer CSS-only motion for static HTML. Use framework motion libraries when already present.
- Avoid scattered micro-animations that do not help the user understand state or priority.
- Respect reduced-motion preferences.
- Make controls familiar: icons for tool actions, tabs for view switching, toggles/checkboxes for binary settings, sliders/inputs for numeric settings, menus for option sets.

## Accessibility and UX quality gate

- Use semantic HTML, proper heading order, form labels, accessible names, descriptive links, and useful alt text.
- Maintain visible focus states and keyboard-reachable controls.
- Check that color is not the only indicator for links, errors, status, selected states, or warnings.
- Aim for WCAG AA contrast for text and important UI controls; adjust palette choices rather than ignoring contrast.
- Keep touch targets large enough for mobile use and avoid cramped interactive clusters.
- Provide immediate state feedback for interactions and clear recovery paths for errors.
- Use progressive disclosure for advanced or secondary material instead of overwhelming the first viewport.
- For component APIs, prefer explicit variants and composition over large sets of boolean mode props.

## Copy and UI language

- Do not put text in the UI that explains the design, visual style, keyboard shortcuts, or implementation unless the product genuinely needs it.
- Replace prompt-scaffolding labels with user-facing labels. For example, use "Teaching note" rather than "AI explanation" in learning interfaces.
- Keep headings sized to their context. Do not use hero-scale text inside compact cards, panels, or sidebars.
- Prefer concrete domain language over generic marketing claims.

## Implementation quality

- Implement working code, not static mockup fragments, unless the user specifically asks for a mockup.
- Keep styles scoped and maintainable. Use semantic HTML and accessible labels.
- Define stable dimensions for fixed-format elements such as boards, grids, toolbar buttons, counters, and tiles.
- Do not introduce unrelated frameworks or asset pipelines unless the project already uses them or the task clearly needs them.
- Preserve existing project conventions when editing an existing app.

## Verification

Before finishing:

- Inspect the page in a browser or with a rendered screenshot whenever possible.
- Check desktop and mobile viewports for overlapping text, clipped labels, broken images, unusable controls, and layout shifts.
- Verify local links/assets and embedded images.
- Check contrast, focus visibility, semantic headings, alt text, descriptive links, and keyboard navigation for any interactive surface.
- Scan the CSS for generic AI-signature patterns: purple gradients, excessive rounded cards, decorative blobs, default font stacks, repeated equal-card grids, and meaningless badges.
- If browser tooling is unavailable, state that limitation and run static checks for links, image references, and obvious fallback/scaffolding markup.

The final result should feel specific to the task, not like a reusable template.
