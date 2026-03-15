# Evaluation Rubric

This project evaluates lightweight LLM workflow reliability for document Q&A.

## Checks
- Output follows the required JSON schema
- Answer includes citations when evidence is found
- Status is correct: answered, not_found, or ambiguous
- Retrieval returns relevant evidence
- Missing information should lead to safe abstention

## Goal
Compare workflow variants and surface failure modes such as:
- missing citations
- unsupported answers
- wrong status
- weak retrieval
- formatting errors