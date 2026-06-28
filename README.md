# AI Assisted Learning Plugin

Transform books, papers, documentation, transcripts, and technical resources into source-faithful, visual, active HTML learning packages.

## What it does

- Preserves source fidelity before adding explanation.
- Produces user-facing `.html` learning packages by default.
- Uses `.excalidraw` files for editable generated diagrams.
- Bundles `enterprise-architecture-diagram` for polished 16:9 embeddable learning maps.
- Bundles `frontend-design` for a final HTML design pass that avoids generic study-guide UI.
- Delegates generated bitmap imagery and visual concept work to sub-agents when available.
- Includes active learning: worked examples, misconceptions, knowledge checks, application tasks, source trail, coverage report, and retention plan.

## Repository layout

```text
.agents/plugins/marketplace.json      # Codex marketplace
.claude-plugin/marketplace.json       # Claude Code marketplace
plugins/ai-assisted-learning/         # Plugin source
```

## Codex

Use the marketplace file at:

```text
.agents/plugins/marketplace.json
```

The plugin source is:

```text
plugins/ai-assisted-learning
```

## Claude Code

Add this repository as a Claude Code marketplace:

```bash
claude plugin marketplace add <path-or-github-url-to-this-repo>
claude plugin marketplace update ai-assisted-learning
claude plugin install ai-assisted-learning@ai-assisted-learning --scope user
```

## Cursor

Cursor compatibility is provided through project rules:

```text
plugins/ai-assisted-learning/.cursor/rules/ai-assisted-learning.mdc
plugins/ai-assisted-learning/cursor/rules/ai-assisted-learning.mdc
```

Copy the `.cursor/rules/ai-assisted-learning.mdc` file into a Cursor project, or open this repository in Cursor and reference the rule when using the workflow.
