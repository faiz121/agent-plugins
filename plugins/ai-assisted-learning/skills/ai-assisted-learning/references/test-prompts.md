# Test prompts

## Should trigger

1. “Teach me chapter 4 of this operating systems PDF and make sure the summary does not miss important details.”
2. “Turn this research paper into a visual learning guide with questions.”
3. “The book explains CPU cache poorly. Find or create diagrams that make it understandable.”
4. “Build a study plan from these Kubernetes docs and quiz me as we go.”
5. “Summarize every chapter, preserve caveats, and show coverage against the source.”
6. “Help me retain this technical book over the next month.”

## Should not trigger automatically

1. “Give me a one-sentence summary of this memo.”
2. “Correct the grammar in this paragraph.”
3. “Merge these two PDF files.”
4. “Create a decorative cover image for my book.”

## Behavioral checks

- Does the result distinguish source-derived and supplemental material?
- Does a chapter summary include a coverage report?
- Does the agent avoid random image search?
- Does it verify external visuals and include provenance?
- Does it ask reasoning-based questions?
- Does it admit incomplete extraction or unverifiable claims?
