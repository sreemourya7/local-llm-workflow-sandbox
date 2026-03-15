# Local LLM Workflow Sandbox + Evaluation Harness

A lightweight local Python project for prototyping document Q&A workflows and evaluating reliability across workflow variants.

## Features
- reusable workflow sandbox
- prompt/workflow variants
- structured JSON outputs
- schema validation
- logging of evaluation runs
- regression checks against a saved baseline
- citation-friendly grounded answers

## Workflow Variants
- `standard`
- `evidence_first`
- `field_extraction`

## Evaluation Checks
- valid output schema
- citation presence
- answered vs not_found behavior
- expected status match
- expected answer match
- regression check against baseline metrics

## Project Structure
- `src/` - pipeline, schema, evaluator, logging, utilities
- `eval/` - questions, expected answers, rubric
- `results/` - saved evaluation runs and baseline
- `notebooks/` - experiment notebook
- `docs/` - document inputs

## Run
```bash
python src\evaluator.py

## Current Baseline
Using the current lightweight demo dataset:

- 6 questions run
- 6 valid outputs
- 4 outputs with citations
- 4 answered
- 6 correct status matches
- 4 expected answer matches

This includes safe abstention behavior for questions whose answers are not present in the documents.

## Variant Behavior
- `standard` returns a concise grounded answer
- `evidence_first` returns evidence plus answer
- `field_extraction` returns a tighter extracted field value when possible

## Windows Run Steps
Open PowerShell in the project folder and run:

```powershell
python src\evaluator.py

## Install
```powershell
pip install -r requirements.txt