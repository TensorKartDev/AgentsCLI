import typer
from rich.console import Console

app = typer.Typer()
console = Console()

@app.command()
def create_agent():
    """Create a new AGX agent package interactively."""
    console.print("[bold green]Welcome to the AGX Agent Package Creator![/bold green]")
    agent_name = typer.prompt("Enter agent name")
    agent_slug = agent_name.lower().replace(" ", "_")
    console.print(f"Creating agent package: [bold]{agent_slug}[/bold]")
    # Folder and file creation logic will go here
    console.print("[bold blue]Agent package structure created.[/bold blue]")

@app.command()
def edit_manifest():
    """Edit an existing agent.yaml manifest interactively."""
    console.print("[bold yellow]Manifest editing coming soon![/bold yellow]")

@app.command()
def edit_workflow():
    """Edit an existing config.yaml workflow interactively."""
    console.print("[bold yellow]Workflow editing coming soon![/bold yellow]")

if __name__ == "__main__":
    app()
