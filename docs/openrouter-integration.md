# OpenRouter Integration

## Purpose

After a successful quality gate, the pipeline sends **real training metrics** to OpenRouter and saves a Markdown evaluation report.

## Module

`src/llm/generate_evaluation_report.py`

## Data sent to OpenRouter

- Model name and version
- Dataset hash (from processed CSV)
- Training parameters from `config/training.yaml`
- Weighted F1 score
- Baseline / threshold (0.90)
- Quality gate result (PASSED/FAILED)
- Warnings if any

## Run locally

```bash
python -m src.training.train
python -m src.training.evaluate
export OPENROUTER_API_KEY=your-key
python -m src.llm.generate_evaluation_report
```

Report saved to: `reports/model-cards/evaluation_report_v1.md`

## Offline fallback

If `OPENROUTER_API_KEY` is not set, a template report is still generated so CI does not fail.

## GitHub Secret

Add `OPENROUTER_API_KEY` in repository Settings → Secrets → Actions.
