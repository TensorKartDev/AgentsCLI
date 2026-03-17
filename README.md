# AgentsCLI

AgentsCLI is a user-friendly Python CLI tool for creating and managing agent packages for the AGX runtime. It is designed for non-developers, using clear prompts and guided workflows.

## Features
- Create new agent packages with required structure
- Generate agent.yaml and config.yaml interactively
- Add sample tools (e.g., resume parser, interview scheduler)
- Edit agent manifests and workflows
- Documentation and help built-in

## Tech Stack
- Python 3.12+
- Typer (for CLI)
- Rich (for colored output and prompts)

## Getting Started
1. Install Python 3.12 or newer
2. Install dependencies:
   ```bash
   pip install typer rich
   ```
3. Run the CLI tool:
   ```bash
   python -m agentscli
   ```

## Example Usage
- Create a new agent package:
  ```bash
  python -m agentscli create-agent
  ```
- Edit an existing agent manifest:
  ```bash
  python -m agentscli edit-manifest
  ```

## Project Structure
```
AgentsCLI/
  agentscli/
    __init__.py
    cli.py
    utils.py
  README.md
  pyproject.toml
  .github/
    copilot-instructions.md
```

## License
MIT
