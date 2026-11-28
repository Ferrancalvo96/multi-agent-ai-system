# Multi-Agent AI System

A deterministic multi-role orchestration baseline for customer policy questions. Researcher, writer and reviewer are Python functions, not autonomous LLM agents. Fictional policies only.

## Architecture
Question -> researcher -> writer -> reviewer -> approved answer or human review.

## Run
```bash
pip install -r requirements.txt
python model.py "returns"
python -m pytest -q
```

## Limitations and roadmap
The reviewer checks exact evidence reproduction, not semantic entailment. Keyword retrieval is limited. No external tools, LLM calls, LangGraph, persistence or actual human review interface yet. Next steps include typed graph state, bounded retries and adversarial evaluation.

## Interview notes
Discuss deterministic baselines, role separation, traceability and why agent autonomy should be justified by evaluation.

AI-assisted independent portfolio prototype.
