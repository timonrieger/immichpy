import typer

from immichpy.cli.config_file import ConfigFile, ConfigKeyError
from immichpy.cli.runtime import print_response
from immichpy.cli.utils import mask, print_


def _require_config() -> ConfigFile:
    """
    Get the config file, exiting if it does not exist.

    :raises typer.Exit: If the config file does not exist
    :return: The config file
    """
    config = ConfigFile()
    if not config.path.exists():
        print_(
            "Config file does not exist. Run [bold]immichpy setup[/bold] to create it.",
            type="error",
        )
        raise typer.Exit(code=1)
    return config


app = typer.Typer(
    help="""Configure the CLI with server details, profiles, and request settings."""
)


@app.command("set")
def set(
    key: str = typer.Argument(..., help="Dot-separated config key"),
    value: str = typer.Option(
        ...,
        "--value",
        "-v",
        help="Value to set (prompts if not provided)",
        prompt="Enter the value",
    ),
) -> None:  # pragma: no cover
    """Set a value in the config file."""
    try:
        ConfigFile().set(key, value)
    except ConfigKeyError as e:
        print_(str(e), type="error")
        raise typer.Exit(code=1)
    print_(f"Successfully set '{key}'!", type="success")


@app.command("get")
def get(
    ctx: typer.Context,
    key: str = typer.Argument(..., help="The key to get from the config"),
    show_secrets: bool = typer.Option(
        False,
        "--show-secrets",
        help="Show secret values without redaction",
    ),
) -> None:  # pragma: no cover
    """Get a value from the config file. Secrets are redacted by default."""
    try:
        value = _require_config().get(key)
    except ConfigKeyError as e:
        print_(str(e), type="error", ctx=ctx)
        raise typer.Exit(code=1)
    if not show_secrets:
        value = mask(value, key=key)
    print_response(value, ctx)


@app.command("reset")
def reset(
    ctx: typer.Context,
    _yes: bool = typer.Option(
        False,
        "--yes",
        "-y",
        help="Skip confirmation",
        prompt="Are you sure you want to reset the config? This will permanently delete the config file",
    ),
) -> None:  # pragma: no cover
    """Reset the configuration by deleting the config file."""
    _require_config().delete()
    print_("Config file removed", type="success", ctx=ctx)


@app.command("open")
def open() -> None:  # pragma: no cover
    """Open the config file in the default editor."""
    typer.launch(str(_require_config().path), locate=True)
