from apare.core.engine import load_workflow, run_workflow

def main():
    workflow = load_workflow("workflows/example.yaml")
    run_workflow(workflow)

if __name__ == "__main__":
    main()
