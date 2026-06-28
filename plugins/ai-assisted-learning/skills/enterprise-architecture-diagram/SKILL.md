---
name: enterprise-architecture-diagram
description: Generate polished enterprise architecture diagram images from topology briefs, cloud architecture descriptions, security/data-flow descriptions, AI gateway diagrams, provider adapter layouts, observability diagrams, and production topology requests. Use when the user asks to create, draw, render, generate, or refine a professional architecture diagram as an image, especially for cloud boundaries, services, clients, data stores, trust zones, arrows, and numbered flows.
---

# Enterprise Architecture Diagram

## Overview

Create a professional 16:9 architecture diagram image from a user's topology brief. Default to generating the image directly with the image generation tool; only return a prompt if the user explicitly asks for prompt text.

## Workflow

1. Extract the diagram contract:
   - Title and subtitle.
   - External actors and clients.
   - Trust boundaries, regions, compliance zones, and ownership zones.
   - Compute, gateway, identity, policy, data, provider, observability, and audit components.
   - Required arrows, dashed lines, dotted telemetry lines, and numbered steps.
   - Negative constraints: technologies not to show, layouts to avoid, and policy/security placement rules.

2. If the brief is missing core content, ask for the minimum missing information before generating:
   - A title or system name.
   - Main components or zones.
   - Important flows or constraints.
   If the user already provided a concrete brief, do not ask for more details.

3. Build one image-generation prompt with this structure:
   - Style and canvas.
   - Layout and containment.
   - Component groups.
   - Flow arrows and line styles.
   - Labels and icon guidance.
   - Architecture rules and negative constraints.

4. Call the image generation tool with the prompt. Do not create SVG, Mermaid, Excalidraw, or slide markup unless the user asks for an editable diagram instead of an image.

## Default Visual Style

Use this baseline unless the user specifies another style:

- Modern technical illustration, like a professional enterprise architecture slide.
- Aspect ratio 16:9.
- Clean off-white background with a subtle grid.
- Thin dark navy outlines, soft shadows, restrained spacing, and clear grouping.
- Restrained palette: navy, teal, blue, amber, purple, and red only for risk, deny, or failure states.
- Simple consistent icons for humans, apps, agents, gateways, identity providers, policy decisions, vaults, tokens, databases, servers, audit logs, approval gates, queues, object stores, observability, and cloud services.
- Large readable labels only. Avoid tiny implementation text.
- Directional arrows and numbered steps only when they clarify the architecture.

Avoid random floating dots, bokeh, decorative blobs, side buses, unnecessary cloud logos, cluttered legends, tiny captions, and marketing-poster composition.

## Architecture Rules

Preserve every user-supplied architecture rule literally. If rules conflict, ask before generating.

Use logical topology unless the user explicitly asks for network topology. Do not add VPCs, subnets, Kubernetes, service meshes, Kafka, ML pipelines, or external provider clouds unless the brief says they exist.

For AI Proxy diagrams, keep policy decisioning inside AI Proxy unless the user explicitly overrides that rule. Represent identity, token vault, audit logs, MCP servers, and security approval as separate components only when they are part of the requested view.

Treat trust boundaries as first-class layout objects. Make them visually dominant enough to show containment, but do not turn the diagram into a network subnet map unless requested.

## Codex CLI Usage

If this skill is available in Codex, invoke it directly from the Codex CLI:

```bash
codex 'Use $enterprise-architecture-diagram to generate a polished architecture diagram image from this brief: <paste brief>'
```

For non-interactive use:

```bash
codex exec 'Use $enterprise-architecture-diagram to generate a polished architecture diagram image from this brief: <paste brief>'
```

If working from Claude and image generation or skill editing is unreliable, ask Codex CLI to do the work from the local shell. For creating or revising this skill, use the skill creator explicitly:

```bash
codex exec 'Use $skill-creator to create or update a skill named enterprise-architecture-diagram. It should turn enterprise architecture briefs into generated 16:9 architecture diagram images, preserve user architecture rules, and include clear Codex CLI usage instructions.'
```

Use `codex resume --last` to continue the most recent interactive Codex session if a follow-up is needed.

## Prompt Pattern

Use this compact pattern for the generated image prompt:

```text
Create a polished enterprise architecture diagram titled "<TITLE>".
Aspect ratio 16:9.

Style: modern technical illustration, off-white subtle grid background, thin dark navy outlines, soft shadows, restrained palette of navy, teal, blue, amber, purple, and red only for risk/deny states. Professional architecture slide, not a marketing poster. Large readable labels only.

Layout: <boundaries, columns, rows, sidebars, containment, relative positions>.

Components: <grouped components with primary labels and short secondary labels>.

Flows: <arrow directions, line colors, dashed/dotted meanings, numbered steps if useful>.

Architecture rules: <must-have constraints and must-not-show items>.

Avoid: random floating dots, bokeh, decorative blobs, side buses, clutter, tiny text, invented technologies, and external services not specified.
```
