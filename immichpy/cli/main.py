"""Main CLI entrypoint."""

from __future__ import annotations

import sys
from importlib.metadata import version

import typer
from rich.console import Console
from typer._click.core import Context, ParameterSource
from typer.core import TyperGroup

from immichpy.cli.commands import activities as activities_commands
from immichpy.cli.commands import albums as albums_commands

# Import command modules
from immichpy.cli.commands import api_keys as api_keys_commands
from immichpy.cli.commands import asset_files as asset_files_commands
from immichpy.cli.commands import authentication as authentication_commands
from immichpy.cli.commands import authentication_admin as authentication_admin_commands
from immichpy.cli.commands import cluster_groups as cluster_groups_commands
from immichpy.cli.commands import config_admin as config_admin_commands
from immichpy.cli.commands import config_public as config_public_commands
from immichpy.cli.commands import config_user as config_user_commands
from immichpy.cli.commands import (
    database_backups_admin as database_backups_admin_commands,
)
from immichpy.cli.commands import duplicates as duplicates_commands
from immichpy.cli.commands import faces as faces_commands
from immichpy.cli.commands import jobs as jobs_commands
from immichpy.cli.commands import libraries as libraries_commands
from immichpy.cli.commands import maintenance_admin as maintenance_admin_commands
from immichpy.cli.commands import map as map_commands
from immichpy.cli.commands import memories as memories_commands
from immichpy.cli.commands import notifications as notifications_commands
from immichpy.cli.commands import notifications_admin as notifications_admin_commands
from immichpy.cli.commands import partners as partners_commands
from immichpy.cli.commands import passkeys as passkeys_commands
from immichpy.cli.commands import people as people_commands
from immichpy.cli.commands import plugins as plugins_commands
from immichpy.cli.commands import queues as queues_commands
from immichpy.cli.commands import search as search_commands
from immichpy.cli.commands import server as server_commands
from immichpy.cli.commands import sessions as sessions_commands
from immichpy.cli.commands import shared_links as shared_links_commands
from immichpy.cli.commands import stacks as stacks_commands
from immichpy.cli.commands import sync as sync_commands
from immichpy.cli.commands import system_config as system_config_commands
from immichpy.cli.commands import system_metadata as system_metadata_commands
from immichpy.cli.commands import tags as tags_commands
from immichpy.cli.commands import timeline as timeline_commands
from immichpy.cli.commands import trash as trash_commands
from immichpy.cli.commands import upload as upload_commands
from immichpy.cli.commands import users_admin as users_admin_commands
from immichpy.cli.commands import views as views_commands
from immichpy.cli.commands import workflows as workflows_commands
from immichpy.cli.consts import (
    API_KEY_URL,
    DEFAULT_FORMAT,
    DEFAULT_PROFILE,
    IMMICH_ACCESS_TOKEN,
    IMMICH_API_KEY,
    IMMICH_API_URL,
    IMMICH_FORMAT,
    IMMICH_PROFILE,
    NON_API_COMMANDS,
    SKIP_CLIENT_SETUP_KEY,
)
from immichpy.cli.types import ClientConfig, FormatMode
from immichpy.cli.utils import mask, print_, resolve_client_config
from immichpy.cli.wrapper import assets as assets_wrapper
from immichpy.cli.wrapper import config as config_commands
from immichpy.cli.wrapper import download as download_wrapper
from immichpy.cli.wrapper import setup as setup_commands
from immichpy.cli.wrapper import users as users_wrapper


class ClientSetupGroup(TyperGroup):
    """Group that decides during parsing whether the invocation needs a client."""

    def parse_args(self, ctx: Context, args: list[str]) -> list[str]:
        rest = super().parse_args(ctx, args)
        ctx.meta[SKIP_CLIENT_SETUP_KEY] = self._skip_client_setup(ctx, args)
        return rest

    def _skip_client_setup(self, ctx: Context, args: list[str]) -> bool:
        if any(opt in args for opt in ctx.help_option_names):
            return True  # help requested
        chain = [*ctx._protected_args, *ctx.args]
        if chain and chain[0] in NON_API_COMMANDS:
            return True  # never need a client
        node: object = self
        for token in chain:
            if not isinstance(node, TyperGroup):
                break  # real command runs
            sub = node.get_command(ctx, token)
            if sub is None:
                break  # unknown subcommand
            node = sub
        return isinstance(node, TyperGroup)  # only leafs need a client


# Global state
app = typer.Typer(
    cls=ClientSetupGroup,
    context_settings={"help_option_names": ["-h", "--help"]},
    no_args_is_help=True,
)
console = Console()
stderr_console = Console(file=sys.stderr)

# Add command modules to the main app
app.add_typer(api_keys_commands.app, name="api-keys", rich_help_panel="API commands")
app.add_typer(
    activities_commands.app, name="activities", rich_help_panel="API commands"
)
app.add_typer(albums_commands.app, name="albums", rich_help_panel="API commands")
app.add_typer(assets_wrapper.app, name="assets", rich_help_panel="API commands")
app.add_typer(
    asset_files_commands.app, name="asset-files", rich_help_panel="API commands"
)
app.add_typer(authentication_commands.app, name="auth", rich_help_panel="API commands")
app.add_typer(
    authentication_admin_commands.app,
    name="auth-admin",
    rich_help_panel="API commands",
)
app.add_typer(
    cluster_groups_commands.app, name="cluster-groups", rich_help_panel="API commands"
)
app.add_typer(
    config_admin_commands.app, name="config-admin", rich_help_panel="API commands"
)
app.add_typer(
    config_public_commands.app, name="config-public", rich_help_panel="API commands"
)
app.add_typer(
    config_user_commands.app, name="config-user", rich_help_panel="API commands"
)
app.add_typer(download_wrapper.app, name="download", rich_help_panel="API commands")
app.add_typer(config_commands.app, name="config", rich_help_panel="Custom commands")
app.command(rich_help_panel="Custom commands")(setup_commands.setup)
app.add_typer(
    duplicates_commands.app, name="duplicates", rich_help_panel="API commands"
)
app.add_typer(faces_commands.app, name="faces", rich_help_panel="API commands")
app.add_typer(jobs_commands.app, name="jobs", rich_help_panel="API commands")
app.add_typer(libraries_commands.app, name="libraries", rich_help_panel="API commands")
app.add_typer(
    maintenance_admin_commands.app,
    name="maintenance-admin",
    rich_help_panel="API commands",
)
app.add_typer(map_commands.app, name="map", rich_help_panel="API commands")
app.add_typer(memories_commands.app, name="memories", rich_help_panel="API commands")
app.add_typer(
    notifications_commands.app, name="notifications", rich_help_panel="API commands"
)
app.add_typer(
    notifications_admin_commands.app,
    name="notifications-admin",
    rich_help_panel="API commands",
)
app.add_typer(partners_commands.app, name="partners", rich_help_panel="API commands")
app.add_typer(passkeys_commands.app, name="passkeys", rich_help_panel="API commands")
app.add_typer(people_commands.app, name="people", rich_help_panel="API commands")
app.add_typer(plugins_commands.app, name="plugins", rich_help_panel="API commands")
app.add_typer(queues_commands.app, name="queues", rich_help_panel="API commands")
app.add_typer(search_commands.app, name="search", rich_help_panel="API commands")
app.add_typer(server_commands.app, name="server", rich_help_panel="API commands")
app.add_typer(sessions_commands.app, name="sessions", rich_help_panel="API commands")
app.add_typer(
    shared_links_commands.app, name="shared-links", rich_help_panel="API commands"
)
app.add_typer(stacks_commands.app, name="stacks", rich_help_panel="API commands")
app.add_typer(sync_commands.app, name="sync", rich_help_panel="API commands")
app.add_typer(
    system_config_commands.app, name="system-config", rich_help_panel="API commands"
)
app.add_typer(
    system_metadata_commands.app, name="system-metadata", rich_help_panel="API commands"
)
app.add_typer(tags_commands.app, name="tags", rich_help_panel="API commands")
app.add_typer(timeline_commands.app, name="timeline", rich_help_panel="API commands")
app.add_typer(trash_commands.app, name="trash", rich_help_panel="API commands")
app.add_typer(upload_commands.app, name="upload", rich_help_panel="API commands")
app.add_typer(users_wrapper.app, name="users", rich_help_panel="API commands")
app.add_typer(
    users_admin_commands.app, name="users-admin", rich_help_panel="API commands"
)
app.add_typer(views_commands.app, name="views", rich_help_panel="API commands")
app.add_typer(workflows_commands.app, name="workflows", rich_help_panel="API commands")
app.add_typer(
    database_backups_admin_commands.app,
    name="backups",
    rich_help_panel="API commands",
)


def version_callback(value: bool) -> None:  # pragma: no cover
    """Show the version and exit.

    :param value: Whether to show the version
    :return: None
    """
    if value:
        print_(f"immichpy CLI {version('immichpy')}", type="text")
        raise typer.Exit(0)


@app.callback(invoke_without_command=False)
def callback(
    ctx: typer.Context,
    verbose: bool = typer.Option(
        False,
        "--verbose",
        "-v",
        help="Show verbose output.",
    ),
    format_mode: FormatMode = typer.Option(
        DEFAULT_FORMAT,
        "--format",
        help="Output format of the CLI.",
        envvar=IMMICH_FORMAT,
    ),
    api_key: str | None = typer.Option(
        None,
        "--api-key",
        help=f"Authorize via API key (get one [link={API_KEY_URL}]here[/link]).",
        envvar=IMMICH_API_KEY,
    ),
    access_token: str | None = typer.Option(
        None,
        "--access-token",
        help="Authorize via access token.",
        envvar=IMMICH_ACCESS_TOKEN,
    ),
    base_url: str | None = typer.Option(
        None,
        "--base-url",
        help="The server to connect to.",
        envvar=IMMICH_API_URL,
    ),
    profile: str = typer.Option(
        DEFAULT_PROFILE,
        "--profile",
        "-p",
        envvar=IMMICH_PROFILE,
        help="The profile to use.",
    ),
    _version: bool = typer.Option(
        False,
        "--version",
        callback=version_callback,
        is_eager=True,
        help="Show version and exit.",
    ),
) -> None:  # pragma: no cover
    ctx.ensure_object(dict)
    ctx.obj["format"] = format_mode
    ctx.obj["verbose"] = verbose
    if not ctx.meta.get(SKIP_CLIENT_SETUP_KEY):
        config = resolve_client_config(
            ClientConfig(
                api_key=api_key,
                access_token=access_token,
                base_url=base_url,
            ),
            profile=profile,
            # we only consider the profile explicit if it was set via the command line
            # environment variables are not considered explicit
            profile_explicit=ctx.get_parameter_source("profile")
            == ParameterSource.COMMANDLINE,
        )
        if not config.base_url:
            print_(
                "No base URL provided. Run 'immichpy setup' to set up a profile or use '--base-url' to specify a base URL.",
                type="error",
            )
            raise typer.Exit(code=1)
        if ctx.obj["verbose"]:
            cli_vars = {
                k: v
                for k, v in ctx.params.items()
                if k in ClientConfig.model_fields and v is not None
            }
            print_("Configuration used:", type="debug", ctx=ctx)
            for field in ClientConfig.model_fields:
                value = mask(getattr(config, field), key=field)
                source = "cli/env" if field in cli_vars else f"profile '{profile}'"
                print_(f"- {field}: {value} (from {source})", type="debug", ctx=ctx)
        if omit_access_token := (config.api_key is not None):
            print_(
                "Omitting access token because API key is provided.",
                type="debug",
                ctx=ctx,
            )
        from immichpy import AsyncClient

        ctx.obj["client"] = AsyncClient(
            api_key=config.api_key,
            access_token=None if omit_access_token else config.access_token,
            base_url=config.base_url,
        )


if __name__ == "__main__":  # pragma: no cover
    app()
