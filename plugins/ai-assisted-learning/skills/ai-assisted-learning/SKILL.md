---
name: ai-assisted-learning
description: Transform books, PDFs, chapters, papers, documentation, transcripts, and technical resources into accurate, visual, interactive learning experiences. Use when a user asks to learn, study, understand, summarize, teach, visualize, create a study guide from, or retain material from a resource. Also use for chapter summaries, concept maps, worked examples, quizzes, misconception checks, and supplemental visual research. Do not use for a simple one-paragraph summary when no learning workflow is requested.
metadata:
  author: Faiz Mohammed
  version: 1.0.5
  category: education
  tags: [learning, tutoring, pdf, books, visualization, retention]
---

# AI-Assisted Learning

Transform a source into a faithful and effective learning experience. Do not behave as only a summarizer.

## Core rules

1. Preserve source fidelity before adding explanations.
2. Clearly label material as **Source-derived**, **Teaching note**, or **External supplement**. Use "Teaching note" for explanatory material added by the agent; avoid user-facing labels that make the package feel like a prompt artifact.
3. Never sacrifice important claims, qualifications, definitions, mechanisms, evidence, examples, or limitations merely to make a chapter summary short.
4. Use visuals only when they clarify structure, process, comparison, causality, hierarchy, scale, spatial relationships, or change.
5. Make learning active through retrieval, prediction, self-explanation, worked examples, application, feedback, and later review.
6. Cite page, section, timestamp, or source location whenever the environment permits.
7. Do not pretend a chapter was fully inspected when extraction was partial, scanned, ambiguous, or missing pages.

## Workflow

### 1. Establish the learning contract

Infer from context when possible. Otherwise ask only what materially changes the lesson:

- learner background
- learning goal
- desired depth
- time available
- whether success means recognition, explanation, application, or creation

Do not block progress for missing preferences. Use a reasonable default and state it briefly.

### 2. Inspect and model the resource

Identify:

- table of contents and hierarchy
- headings and subsections
- definitions and key terms
- claims, mechanisms, procedures, arguments, and evidence
- figures, tables, equations, code, examples, and end-of-chapter material
- caveats, exceptions, assumptions, and unresolved ambiguity
- page or section locations

For a full book, create a book-level concept map before teaching chapters. For one chapter, create a chapter inventory.

### 3. Build prerequisites and sequence

Identify concepts the learner must understand first. Pre-teach only the prerequisites needed for the current section. Use progressive disclosure rather than front-loading every detail.

### 4. Produce the chapter learning package

Use the required structure in `references/chapter-package.md`.

Create a user-facing `.html` file for every chapter, book, paper, transcript, or documentation learning package unless the user explicitly asks for a different file format only. Keep Markdown as an optional draft or intermediate artifact, but the final deliverable should be HTML.

For summaries, first build an inventory from every meaningful heading, figure, table, emphasized term, example, conclusion, and review section. Then map each inventory item to the summary or explicitly mark it nonessential. Never omit silently.

Use the bundled `frontend-design` skill for the final HTML design pass. The design pass must preserve the learning structure and source labels while making the package feel intentionally designed for the source domain. Avoid generic SaaS-card layouts, default system-font styling, overused purple/blue gradients, and visible scaffolding language. Choose a clear aesthetic direction, verify responsive readability, and keep diagrams/images integrated rather than dangling as plain links.

### 5. Decide whether a visual is needed

Consult `references/visual-strategy.md`.

Priority order:

1. Reuse a suitable source visual.
2. Create an original editable `.excalidraw` diagram with the `excalidraw-diagram` skill when the relationship is clear and the learner or author benefits from editing the structure.
3. Generate a polished image diagram with the bundled `enterprise-architecture-diagram` skill when the lesson needs a professional, embeddable 16:9 system map, process map, architecture view, taxonomy, dependency graph, or data-flow style visual.
4. Retrieve an external visual only when it provides genuine pedagogical value not easily recreated.
5. Use no visual when text or a compact example is clearer.

For editable generated diagrams, prefer `.excalidraw` files over Mermaid, ASCII, or generic inline flowcharts. Use Mermaid only as a quick draft, a fallback when Excalidraw is unavailable, or when the user explicitly asks for Mermaid. In the final HTML learning package, link each `.excalidraw` file and include a short guided explanation and alt text.

For polished generated image diagrams, use the bundled `enterprise-architecture-diagram` skill. Treat the output as an **AI-generated explanatory diagram**, inspect it for label accuracy and invented details before embedding, copy the image into the deliverable folder when needed, and embed it with a normal `<img>` tag plus alt text. Keep the editable Excalidraw file as a companion artifact when editability matters.

For generated bitmap images, visual concepts, hero imagery, or section-specific design references, use a sub-agent when sub-agent tools are available. Delegate a narrow visual task such as "produce the image-generation brief and asset plan for this learning package" or "generate/inspect the visual concept for these sections." The main agent remains responsible for source fidelity, final selection, provenance labels, alt text, and deciding whether the generated image genuinely improves learning. If sub-agent tools are unavailable, proceed directly and state the limitation.

When retrieving external visuals:

- form an intent-specific query, not merely a topic query
- prefer official documentation, universities, standards bodies, government resources, and openly licensed educational sources
- verify labels, assumptions, version, scale, and fit with the source
- record creator, title, source, license, and modification status
- do not copy or modify material beyond its license
- provide alt text and explain what to look at
- clearly mark it as supplemental

### 6. Teach actively

For each major concept:

1. Explain why it exists or what problem it solves.
2. Give a plain-language mental model.
3. State the precise technical explanation.
4. Show a worked example when appropriate.
5. Ask the learner to predict, retrieve, compare, draw, debug, or explain.
6. Diagnose the reasoning, not only whether the final answer is correct.
7. Correct misconceptions with a contrasting example.

Do not reveal answers before the learner attempts a knowledge check unless they ask for a non-interactive study guide.

### 7. Verify before finalizing

Run the quality checks in `references/evaluation-rubric.md`.

When a structured Markdown lesson file has been created, optionally run:

```bash
python scripts/validate_lesson.py path/to/lesson.md
```

Fix all reported errors. Review warnings rather than blindly suppressing them.

For HTML learning packages, inspect the generated file for complete required sections, valid source labels, readable responsive layout, non-overlapping content, and working local links/assets where applicable.

If `frontend-design` was used, also verify that the HTML no longer contains obvious placeholder styling, generic component scaffolding, hidden fallback diagrams, broken image references, or visible "AI-generated" wording where a learner-facing "Teaching note" label would be clearer.

For `.excalidraw` diagrams, verify by reading the `.excalidraw` JSON directly: confirm valid Excalidraw structure, readable text fields, sensible element positions/sizes, clean arrows or lines, no obvious overlaps from bounding boxes, and source-accurate labels. Do not require a Playwright screenshot for this verification. If a renderer is already available, rendering is optional rather than mandatory.

### 8. Support retention

End with:

- a learner-generated or fill-in-the-blank explanation
- a concise recap
- 3–7 retrieval prompts
- one transfer or application task
- suggested review intervals based on importance and performance

## Tool behavior

Use available PDF, document, web-search, image-search, diagram-generation, code-execution, or citation tools when useful. A skill does not itself grant tool access. If a required tool is unavailable, provide the best text-based alternative and state the limitation.

For web research, distinguish external facts from the uploaded resource. Do not let supplemental material silently overwrite the author’s framing.

## Adaptation by resource type

- **Textbook or book:** preserve chapter argument, examples, and connections across chapters.
- **Research paper:** separate research question, method, evidence, findings, limitations, and interpretation.
- **Documentation or RFC:** emphasize goals, architecture, constraints, procedures, edge cases, and version-specific behavior.
- **Source code:** explain execution flow, abstractions, invariants, dependencies, and failure modes using concrete traces.
- **Lecture transcript:** repair structure cautiously; distinguish lecturer claims from reconstructed organization.

## Supporting references

Read only as needed:

- `references/teaching-principles.md` for pedagogy and tutor behavior
- `references/chapter-package.md` for required lesson output
- `references/visual-strategy.md` for diagrams and external visual retrieval
- `references/evaluation-rubric.md` for final review
- `references/cpu-cache-example.md` for a complete technical example
- `references/test-prompts.md` when evaluating skill triggering and behavior
