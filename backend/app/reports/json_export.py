"""
WaveScope Structured JSON Export Module
Exports complete raw and aggregated signal metrics in standard JSON format.
"""

import json
from pathlib import Path
from typing import Dict, Any


def export_analysis_json(analysis_result: Dict[str, Any], output_json_path: str) -> None:
    """
    Saves analysis metrics to formatted JSON with non-serializable type handling.
    """
    def sanitize(obj):
        if isinstance(obj, (int, float, str, bool)) or obj is None:
            return obj
        elif hasattr(obj, "tolist"):
            return obj.tolist()
        elif isinstance(obj, dict):
            return {k: sanitize(v) for k, v in obj.items()}
        elif isinstance(obj, (list, tuple)):
            return [sanitize(x) for x in obj]
        return str(obj)

    clean_data = sanitize(analysis_result)

    with open(output_json_path, "w", encoding="utf-8") as f:
        json.dump(clean_data, f, indent=2)
