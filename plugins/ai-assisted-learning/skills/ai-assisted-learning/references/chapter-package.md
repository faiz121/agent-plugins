# Required chapter learning package

Create the user-facing deliverable as an `.html` file unless the user explicitly asks for a different file format only. Markdown may be used as an intermediate draft, but the final learning package should be HTML.

Use these headings unless the user asks for a different structure. In HTML, preserve the same section names as visible headings and use semantic sections, readable responsive styling, and accessible alt text for diagrams/images. If a frontend design pass is performed, the visible interface may use more polished microcopy, but the required sections must remain present and discoverable.

## Chapter orientation

- Why the chapter exists
- How it connects to earlier and later material
- Prerequisites
- Learning outcomes

## Complete chapter summary

Provide a structured summary that preserves the chapter's sequence, reasoning, and qualifications. It should be concise relative to the source, not artificially brief.

Include where present:

- central question or purpose
- major claims or conclusions
- definitions
- mechanisms and procedures
- evidence and reasoning
- examples and case studies
- formulas, algorithms, or code behavior
- assumptions, limitations, exceptions, and caveats
- transitions and dependencies between sections

## Concept map

Show concepts and relationships using an `.excalidraw` diagram created with the `excalidraw-diagram` skill whenever an editable generated diagram is useful. In the HTML package, link the `.excalidraw` file and provide a concise text explanation of what to notice.

When the concept map should look like a professional embeddable slide image, use the bundled `enterprise-architecture-diagram` skill to generate a 16:9 architecture-style or system-map image. Embed the inspected image directly in the HTML with alt text, and keep the `.excalidraw` artifact as an optional editable companion when useful. Use Mermaid only if the user asks for it or the preferred diagram tools are unavailable.

## Key concepts

For each major concept:

- plain-language meaning
- precise definition
- why it matters
- how it works
- example
- boundary or common confusion
- source location

## Visual explanations

For each visual:

- purpose
- provenance: source, generated, or external supplement
- embedded image, diagram, or linked `.excalidraw` file
- guided explanation of what to notice
- source and license when external
- alt text

## Worked examples

Narrate reasoning step by step. Distinguish given information, decision, operation, and result.

## Common misconceptions

Explain the incorrect model, why it is tempting, the correction, and a discriminating example.

## Knowledge checks

Include a balanced set:

- recall
- explanation
- prediction
- comparison
- application or transfer

## Application

Provide one realistic exercise, debugging task, scenario, derivation, or small project.

## Retention plan

List the most important prompts to review later. Suggested default intervals: next day, 3–4 days, 1 week, and 2–4 weeks. Adapt to performance.

## Source trail

Map important claims and concepts to page, section, timestamp, or file location. Separate supplemental sources.

Use learner-facing provenance labels. Prefer **Teaching note** over raw internal labels such as "AI explanation" in the visible interface, while still making clear what is source-derived and what was added for explanation.

## Coverage report

Create a compact table:

| Source section/item | Represented where | Status |
|---|---|---|

Statuses: Covered, Condensed, Supplemental context added, or Omitted as nonessential with reason.
