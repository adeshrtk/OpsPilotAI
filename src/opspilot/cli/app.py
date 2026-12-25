from importlib.metadata import PackageNotFoundError, version

import typer
from rich.console import Console
from rich.table import Table

from opspilot.core.config import get_settings
from opspilot.core.logging import configure_logging

app = typer.Typer(
    name="opspilot",
    help="OpsPilot AI - Agentic IT Operations and Incident Management.",
    no_args_is_help=True,
    pretty_exceptions_enable=False,
)

console = Console()


@app.callback()
def initialize() -> None:
    """Initialize application-wide services."""

    settings = get_settings()
    configure_logging(settings)


@app.command()
def version_info() -> None:
    """Display the installed OpsPilot version."""

    try:
        installed_version = version("opspilot-ai")
    except PackageNotFoundError:
        installed_version = get_settings().app_version

    console.print(f"[bold cyan]OpsPilot AI[/bold cyan] {installed_version}")


@app.command()
def info() -> None:
    """Display application environment information."""

    settings = get_settings()

    table = Table(title="OpsPilot AI - Application Information")
    table.add_column("Setting", style="cyan")
    table.add_column("Value", style="green")

    table.add_row("Application", settings.app_name)
    table.add_row("Version", settings.app_version)
    table.add_row("Environment", settings.environment)
    table.add_row("Log level", settings.log_level)
    table.add_row("Log format", settings.log_format)
    table.add_row("OpenAI model", settings.openai_model)
    table.add_row("Ollama model", settings.ollama_model)
    table.add_row("Ollama endpoint", settings.ollama_base_url)
    table.add_row("LangSmith tracing", str(settings.langsmith_tracing))

    console.print(table)


@app.command("check-config")
def check_config() -> None:
    """Validate application configuration."""

    settings = get_settings()

    console.print("[green]Configuration validation successful.[/green]")
    console.print(f"Environment: {settings.environment}")
    console.print(f"Log level: {settings.log_level}")

    if settings.langsmith_tracing and not settings.langsmith_api_key:
        console.print(
            "[yellow]Warning: LangSmith tracing is enabled, "
            "but LANGSMITH_API_KEY is not configured.[/yellow]"
        )

    if not settings.openai_api_key:
        console.print(
            "[yellow]OpenAI API key is not configured. "
            "Cloud model calls will not be available yet.[/yellow]"
        )


if __name__ == "__main__":
    app()
