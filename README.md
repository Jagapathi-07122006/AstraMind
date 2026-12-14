# AstraMind

AstraMind is a deterministic study-support prototype for planning revision and creating recall cards from learner-provided notes.

## Features
- Create a time-bounded study plan across topics.
- Generate simple revision cards from supplied notes.
- Check whether requested topics appear in a plan.
- Export results as JSON or Markdown.

## Limits
This version uses deterministic rules. It does not browse the web, call an LLM, grade learner answers, or measure actual mastery.

## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Create a study plan
```bash
PYTHONPATH=src python -m astramind.cli --topics "Python,Statistics,Machine Learning" --minutes 120 --format markdown --output study_plan.md
```

## Generate revision cards
```bash
PYTHONPATH=src python -m astramind.cli --topics "Python" --minutes 60 --notes examples/sample_notes.txt --cards --format markdown
```

## Test and validate
```bash
PYTHONPATH=src pytest -q
python verification/readiness_audit.py
python verification/security_audit.py
opengap validate -d .
```
