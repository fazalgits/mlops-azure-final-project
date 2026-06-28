"""OpenRouter integration — generate model evaluation reports."""

from __future__ import annotations

import json
import logging
from pathlib import Path
from typing import Any

import httpx

from src.training.evaluate import evaluate_quality_gate
from src.utils.config import get_project_config, get_training_config, resolve_data_path
from src.utils.env import get_env

logger = logging.getLogger(__name__)

OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"


def build_evaluation_prompt(metadata: dict[str, Any]) -> str:
    """Build a structured prompt from real training/evaluation results."""
    return (
        "You are an MLOps engineer writing a concise Markdown model evaluation report.\n"
        "Use the following REAL metrics and metadata. Do not invent numbers.\n\n"
        f"Model name: iris-classifier\n"
        f"Model version: {metadata.get('model_version', '1')}\n"
        f"Dataset: Iris (sklearn)\n"
        f"Dataset hash: {metadata.get('dataset_hash', 'unknown')}\n"
        f"Training parameters: {json.dumps(metadata.get('training_params', {}))}\n"
        f"Weighted F1 score: {metadata.get('f1_score')}\n"
        f"Baseline F1 (minimum acceptable): {metadata.get('baseline_f1')}\n"
        f"Quality gate result: {metadata.get('quality_gate_result')}\n"
        f"Warnings: {metadata.get('warnings', 'None')}\n\n"
        "Write sections: Summary, Metrics, Gate Result, Risks, Recommendation."
    )


def generate_report_with_openrouter(metadata: dict[str, Any]) -> str:
    """Call OpenRouter API to generate a Markdown evaluation report."""
    api_key = get_env("OPENROUTER_API_KEY")
    if not api_key or api_key.startswith("your-"):
        logger.warning("OPENROUTER_API_KEY not set — returning template report")
        return _fallback_report(metadata)

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "HTTP-Referer": "https://github.com/fazalgits/mlops-azure-final-project",
    }
    payload = {
        "model": get_env("OPENROUTER_MODEL", "mistralai/mistral-7b-instruct"),
        "messages": [{"role": "user", "content": build_evaluation_prompt(metadata)}],
        "max_tokens": 800,
    }

    response = httpx.post(OPENROUTER_URL, headers=headers, json=payload, timeout=60.0)
    response.raise_for_status()
    data = response.json()
    return data["choices"][0]["message"]["content"]


def _fallback_report(metadata: dict[str, Any]) -> str:
    """Offline fallback when OpenRouter is unavailable."""
    return (
        "# Model Evaluation Report (Offline Fallback)\n\n"
        f"- **Model version:** {metadata.get('model_version')}\n"
        f"- **F1 score:** {metadata.get('f1_score')}\n"
        f"- **Quality gate:** {metadata.get('quality_gate_result')}\n"
        f"- **Dataset hash:** {metadata.get('dataset_hash')}\n"
    )


def collect_metadata() -> dict[str, Any]:
    """Gather real evaluation metadata for the OpenRouter prompt."""
    from src.data.version_data import compute_file_hash

    config = get_project_config()
    training = get_training_config()
    eval_result = evaluate_quality_gate()

    processed_path = (
        resolve_data_path(config["paths"]["data_processed"])
        / config["dataset"]["processed_filename"]
    )

    return {
        "model_version": get_env("MODEL_VERSION", "1"),
        "dataset_hash": compute_file_hash(processed_path) if processed_path.exists() else "unknown",
        "training_params": training.get("training", {}),
        "f1_score": eval_result.metric_value,
        "baseline_f1": eval_result.threshold,
        "quality_gate_result": "PASSED" if eval_result.passed else "FAILED",
        "warnings": "None" if eval_result.passed else "Model below F1 threshold",
    }


def save_evaluation_report(output_dir: Path | None = None) -> Path:
    """Generate and save Markdown report to reports/model-cards/."""
    metadata = collect_metadata()
    markdown = generate_report_with_openrouter(metadata)

    if output_dir is None:
        output_dir = resolve_data_path("reports/model-cards")
    output_dir.mkdir(parents=True, exist_ok=True)

    report_path = output_dir / f"evaluation_report_v{metadata['model_version']}.md"
    report_path.write_text(markdown, encoding="utf-8")
    logger.info("Saved evaluation report: %s", report_path)
    return report_path


def main() -> None:
    """CLI entry point."""
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    path = save_evaluation_report()
    print(f"Report saved to: {path}")


if __name__ == "__main__":
    main()
