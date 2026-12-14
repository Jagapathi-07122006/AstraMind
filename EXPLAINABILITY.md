# AstraMind — Implementation Explainability

## Decision and Reasoning
The implementation in `src/astramind/core.py` uses explicit deterministic rules. `create_study_plan()` divides the available minutes across the supplied topics, allocates any remainder in topic order, and creates one study block per topic with a short review action. `generate_revision_cards()` splits supplied notes into sentences and turns eligible sentences into simple recall prompts using the original sentence as the answer. `check_learning_coverage()` compares normalized topic names against the supplied topic list and reports missing topics. These functions do not use an LLM or infer mastery.

## Inputs and Data Sources
The CLI in `src/astramind/cli.py` accepts a topic list, available study time, and an optional text file containing notes. The core functions accept Python strings, lists of topic names, and integer time values. Example input files are stored in `examples/`. AstraMind uses only the user's supplied topics and notes; it does not browse the web, access external databases, or use hidden datasets.

## Implementation and Outputs
`create_study_plan()` returns the total available minutes and ordered study blocks. Each block includes a topic, allocated duration, and review action. `generate_revision_cards()` returns prompt-and-answer pairs with a source sentence retained for traceability. `check_learning_coverage()` returns the requested topics, covered topics, missing topics, and a coverage ratio. The CLI can print JSON or save Markdown output.

## Limits and Known Issues
Sentence splitting and recall-prompt generation are rule-based and may produce awkward or overly broad questions. Time allocation is equal rather than personalized to topic difficulty. Coverage indicates whether a topic was included, not whether it was understood or mastered. AstraMind does not grade answers, verify external facts, browse sources, or call an LLM. Human review remains necessary.
