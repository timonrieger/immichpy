import json
from typing import Any, cast, overload

import rtoml
import typer
from rich import print as print_rich
from rich import print_json
from rich.table import Table

from immichpy.cli.config_file import ConfigFile, ConfigKeyError
from immichpy.cli.consts import DEFAULT_FORMAT, SECRET_KEYS
from immichpy.cli.types import ClientConfig, FormatMode, PrintType


def resolve_client_config(
    config: ClientConfig, profile: str, profile_explicit: bool = False
) -> ClientConfig:
    """
    Fill the unset fields of ``config`` from a profile in the config file.

    :param config: The config given on the command line or by environment variables
    :param profile: The profile to read
    :param profile_explicit: Whether the profile was explicitly set by the user
    :raises typer.Exit: If the profile is not found in the config
    :return: The resolved config
    """
    try:
        profile_data: dict[str, Any] = ConfigFile().get(f"profiles.{profile}")
    except ConfigKeyError:
        if profile_explicit:
            print_(
                f"Profile '{profile}' not found. Run immichpy setup --profile {profile}.",
                type="error",
            )
            raise typer.Exit(code=1)
        profile_data = {}

    return ClientConfig(
        api_key=config.api_key or profile_data.get("api_key"),
        access_token=config.access_token or profile_data.get("access_token"),
        base_url=config.base_url or profile_data.get("base_url"),
    )


def _is_secret_key(key: str) -> bool:
    """Check if a key indicates a secret value.

    :param key: The key to check
    :return: True if the key indicates a secret value, False otherwise
    """
    return any(secret in key.lower() for secret in SECRET_KEYS)


def _redact_secret(secret: str, start: int = 3, end: int = 3) -> str:
    """
    Redact a secret by showing only the first `start` and last `end` characters.

    :param secret: The secret string to redact
    :param start: Number of characters to show at the start (default: 3)
    :param end: Number of characters to show at the end (default: 3)
    :return: The redacted secret string
    """
    if not secret:
        return ""

    length = len(secret)
    if length <= start + end:
        return "*" * length

    return secret[:start] + "*" * (length - start - end) + secret[-end:]


@overload
def mask(obj: str, start: int = 3, end: int = 3, key: str | None = None) -> str: ...


@overload
def mask(
    obj: list[Any], start: int = 3, end: int = 3, key: str | None = None
) -> list[Any]: ...


@overload
def mask(
    obj: dict[str, Any], start: int = 3, end: int = 3, key: str | None = None
) -> dict[str, Any]: ...


@overload
def mask(obj: Any, start: int = 3, end: int = 3, key: str | None = None) -> Any: ...


def mask(obj: Any, start: int = 3, end: int = 3, key: str | None = None) -> Any:
    """
    Recursively mask secret values in nested dictionaries and lists.

    :param obj: The object to mask (dict, list, or any other type)
    :param start: Number of characters to show at the start (default: 3)
    :param end: Number of characters to show at the end (default: 3)
    :param key: Optional key path for top-level values to check if they're secrets
    :return: The masked object with secrets redacted using _redact_secret
    """
    if isinstance(obj, dict):
        return {
            k: (
                _redact_secret(v, start, end)
                if _is_secret_key(k) and isinstance(v, str)
                else mask(v, start, end, k)
            )
            for k, v in obj.items()
        }
    if isinstance(obj, list):
        return [mask(v, start, end) for v in obj]
    if isinstance(obj, str) and (key is None or _is_secret_key(key)):
        return _redact_secret(obj, start, end)
    return obj


def _print_table(data: Any) -> None:  # pragma: no cover
    """
    Print data as a table using rich.
    For dicts: creates a table with key/value columns.
    For lists: prints multiple tables.
    """
    if isinstance(data, list):
        for item in data:
            _print_table(item)
    elif isinstance(data, dict):
        _print_dict_table(data)
    else:
        print_rich(str(data))


def _print_dict_table(data: dict[str, Any]) -> None:  # pragma: no cover
    """Print a dictionary as a table with key and value columns."""
    table = Table(show_header=True, header_style="bold")
    table.add_column("Key", style="cyan")
    table.add_column("Value", style="green")

    for key, value in data.items():
        table.add_row(key, str(value))

    print_rich(table)


def _to_toml(data: Any) -> str:
    """
    Render JSON data as TOML. TOML has no null, so ``None`` values are omitted.

    :param data: The decoded JSON data
    :return: TOML for a dict, an ``[[items]]`` array of tables for a list,
        and the plain value for anything else
    """
    if isinstance(data, list):
        data = {"items": data}
    if isinstance(data, dict):
        return rtoml.dumps(data, none_value=None).rstrip()
    return str(data)


def print_(
    message: str,
    *,
    type: PrintType,
    ctx: typer.Context | None = None,
) -> None:
    """
    Print a message in the given format as a rich print or a plain print.
    :param message: The message to print
    :param type: The type of the message
    :param ctx: The context to use
    """
    match type:
        case "json":
            try:
                format_mode = cast(FormatMode, ctx.obj.get("format", DEFAULT_FORMAT))  # ty: ignore[unresolved-attribute]
            except (AttributeError, KeyError):
                format_mode = DEFAULT_FORMAT
            match format_mode:
                case "pretty":
                    print_json(message)
                case "json":
                    print(message)
                case "table":  # pragma: no cover
                    try:
                        data = json.loads(message)
                        _print_table(data)
                    except json.JSONDecodeError:
                        print(message)
                    print_("The 'table' format is experimental.", type="warning")
                case "toml":
                    try:
                        print(_to_toml(json.loads(message)))
                    except json.JSONDecodeError:
                        print(message)
        case "text":
            print(message)
        case "info":
            print_rich(message)
        case "warning":
            print_rich(f"[yellow][bold][Warning][/bold] {message}[/yellow]")
        case "error":
            print_rich(f"[red][bold][Error][/bold] {message}[/red]")
        case "success":
            print_rich(f"[green][bold][Success][/bold][/green] {message}")
        case "debug":
            if ctx is not None and ctx.obj["verbose"]:
                print_rich(f"[blue][bold][Debug][/bold] {message}[/blue]")
