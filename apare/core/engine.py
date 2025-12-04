import yaml
from .registry import STEP_REGISTRY


def load_workflow(path: str) -> dict:
    """Load a YAML workflow file into a Python dict."""
    with open(path, "r") as f:
        return yaml.safe_load(f)


def run_workflow(workflow: dict) -> None:
    """Run all steps in the workflow in order."""
    print(f"\n🚀 Running workflow: {workflow['name']}\n")

    for step in workflow["steps"]:
        step_type = step["type"]
        handler = STEP_REGISTRY.get(step_type)

        if not handler:
            raise ValueError(f"No handler registered for step type: {step_type}")

        print(f"> Running step: {step_type}")
        handler(step)  # pass the whole step config

    print("\n🎉 Workflow completed successfully!\n")
