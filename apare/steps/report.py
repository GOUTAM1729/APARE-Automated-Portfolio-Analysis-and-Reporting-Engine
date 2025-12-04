import json
from pathlib import Path


def generate_report(params: dict) -> None:
    input_path = Path(params["input"])
    output_path = Path(params["output"])

    print(f"   → Generating report from {input_path}")

    with open(input_path, "r") as f:
        metrics = json.load(f)

    lines = []
    lines.append("=== Portfolio Performance Report ===\n\n")
    for k, v in metrics.items():
        if isinstance(v, float):
            lines.append(f"{k}: {v:.4f}\n")
        else:
            lines.append(f"{k}: {v}\n")

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w") as f:
        f.writelines(lines)

    print(f"   ✓ Report generated → {output_path}")
