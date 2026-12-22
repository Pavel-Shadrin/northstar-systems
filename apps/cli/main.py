import typer

from packages.core.config import settings

app = typer.Typer(
    name="ai-data-platform",
    help="AI Data Preparation and Agent Enablement Platform",
)


@app.command()
def info():
    """Display platform information."""
    typer.echo(f"Application: {settings.app_name}")
    typer.echo(f"Version: {settings.app_version}")
    typer.echo(f"Environment: {settings.environment}")


@app.command()
def status():
    """Check the local platform configuration."""
    typer.echo("Platform configuration loaded successfully.")
    typer.echo("Status: Ready for development")


if __name__ == "__main__":
    app()
