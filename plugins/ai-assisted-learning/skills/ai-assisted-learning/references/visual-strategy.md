# Visual strategy

## Visual decision test

Create or retrieve a visual only when it improves one of these:

- hierarchy or containment
- sequence or state change
- architecture or data flow
- spatial relationship
- comparison or trade-off
- cause and effect
- quantity, trend, or distribution
- mapping between representations

Do not add a visual only to make the lesson look engaging.

## Choose the simplest form

- hierarchy: tree or layered diagram
- process: flowchart or sequence diagram
- architecture: component and data-flow diagram
- state behavior: state machine or annotated timeline
- comparison: table or aligned diagrams
- quantitative relationship: chart with units and assumptions
- spatial concept: labeled schematic
- algorithm: trace table plus step diagram

## Generated diagram format

For original editable diagrams, use the `excalidraw-diagram` skill and create a `.excalidraw` file as the primary diagram artifact. The diagram should make a visual argument, not merely place labels in boxes. Prefer Excalidraw patterns such as timelines, trees, fan-out, convergence, cycles, assembly lines, and side-by-side comparisons.

For polished generated image diagrams, use the bundled `enterprise-architecture-diagram` skill when the visual is best represented as a professional 16:9 slide-style map. This is appropriate for:

- architecture, data-flow, trust-boundary, or dependency maps
- taxonomy maps where containment and flow matter
- process maps that should be embedded directly into HTML
- system-like learning diagrams where a rendered image is more useful than an editable canvas

Do not use `enterprise-architecture-diagram` for purely decorative section art, vague conceptual mood imagery, or diagrams where tiny labels would be required.

Avoid Mermaid, ASCII art, and generic inline flowcharts in final learning packages unless:

- the user explicitly asks for that format
- the Excalidraw skill is unavailable
- the visual is a temporary draft rather than a final diagram

For final HTML learning packages, link the `.excalidraw` file next to the explanation. Include alt text and what to notice. An exported PNG/SVG is optional, not required, when the `.excalidraw` file is present.

For final HTML learning packages with a generated image diagram, copy the image into the deliverable folder and embed it with `<img>` plus alt text. Inspect the generated image before embedding. Reject or regenerate it if it introduces invented systems, incorrect labels, illegible text, misleading hierarchy, or decorative clutter.

When both formats are useful, provide both:

- `.excalidraw` for editable source and future revisions
- rendered image diagram for the learner-facing HTML experience

## Generated bitmap images and visual concepts

When generated bitmap images, page concepts, hero imagery, section art, or design references might help the learning package, use a sub-agent when sub-agent tools are available. Delegate a narrow visual task, for example:

- decide whether a bitmap image adds pedagogical value beyond diagrams and text
- write an image-generation brief tied to the source material
- generate or inspect concept imagery for the HTML learning package
- return an asset inventory with intended placement, alt text, and provenance notes

The main agent must review the sub-agent's output before embedding anything. It remains responsible for source fidelity, copyright/provenance labeling, accessibility, and rejecting images that are decorative, misleading, too generic, or not worth the learner's attention. If sub-agent tools are unavailable, proceed directly and note the limitation.

## Frontend design pass

Run a final design pass with the bundled `frontend-design` skill on the HTML package after the learning content and visuals are complete. The goal is not decoration; it is to make the study package easier to scan, more memorable, and less generic.

The design pass should:

- choose a specific aesthetic direction that fits the source domain
- preserve all required learning sections and source-trail/coverage information
- integrate diagrams and images as first-class learning objects
- use responsive layout constraints so text and visuals do not overlap
- replace scaffolding labels such as "AI explanation" with learner-facing labels such as "Teaching note"
- avoid generic SaaS-card pages, default system-font visual language, overused gradients, placeholder hero sections, and hidden fallback markup

Verify local anchors, image references, and diagram links after the design pass.

## Excalidraw verification

Verify `.excalidraw` diagrams by reading the JSON directly. Check:

- top-level `type`, `version`, `elements`, `appState`, and `files`
- text elements contain readable learner-facing text
- coordinates, widths, and heights create a coherent layout
- arrows or lines connect the intended concepts
- obvious bounding boxes do not overlap unintentionally
- colors, shapes, and labels encode meaning rather than decoration
- labels and examples are faithful to the source

Do not require Playwright screenshots for Excalidraw verification. Rendering is optional if a renderer is already available and useful, but direct `.excalidraw` review is sufficient.

## External visual workflow

1. State the exact learning gap.
2. Search for the mechanism, relationship, or architecture—not only the topic name.
3. Prefer authoritative and openly reusable sources.
4. Inspect the original page, not an isolated image-search thumbnail.
5. Verify technical correctness against both the chapter and a reliable authority.
6. Check whether the visual is too advanced, cluttered, outdated, or based on incompatible assumptions.
7. Record title, creator, source, license, modification status, and retrieval date.
8. Add attribution and alt text.
9. Explain what the learner should notice.

## Retrieval versus generation

Generate a new diagram when:

- the concept is simple and factual
- the source's exact framing matters
- an external image would introduce irrelevant details
- licensing is uncertain

Retrieve an external visual when:

- it contains authoritative measurements, a canonical standard diagram, a historical artifact, or specialized imagery difficult to recreate faithfully
- the license permits the intended use

## Provenance labels

Use one of these labels directly beside the visual:

- Source visual
- AI-generated explanatory diagram
- External supplemental visual

Never present an AI-generated diagram as if it came from the resource.

In learner-facing HTML, keep provenance visible but polished. For example, "Generated explanatory diagram" or "Teaching diagram" is usually better interface copy than raw internal wording.
