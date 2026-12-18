"""Generated CLI commands for Sessions tag (auto-generated, do not edit)."""

from __future__ import annotations

from enum import StrEnum
from typing import TYPE_CHECKING, Literal
from uuid import UUID

import typer

if TYPE_CHECKING:
    from immichpy import AsyncClient

from immichpy.cli.runtime import print_response, run_command, set_nested
from immichpy.client.generated.models import SessionCreateDto, SessionUpdateDto

app = typer.Typer(
    help="""A session represents an authenticated login session for a user. Sessions also appear in the web application as "Authorized devices".\n\n[link=https://api.immich.app/endpoints/sessions]Immich API documentation[/link]"""
)


class CreateSessionUnset(StrEnum):
    DEVICE_OS = "device-os"
    DEVICE_TYPE = "device-type"


@app.command("create-session", deprecated=False, rich_help_panel="API commands")
def create_session(
    ctx: typer.Context,
    device_os: str | None = typer.Option(None, "--device-os", help=r"""Device OS"""),
    device_type: str | None = typer.Option(
        None, "--device-type", help=r"""Device type"""
    ),
    duration: int | None = typer.Option(
        None,
        "--duration",
        help=r"""Session duration in seconds""",
        min=1,
        max=9007199254740991,
    ),
    unset: list[CreateSessionUnset] = typer.Option(
        [], "--unset", help="Set a field to null, repeat for several"
    ),
) -> None:
    """Create a session

    [link=https://api.immich.app/endpoints/sessions/createSession]Immich API documentation[/link]
    """
    kwargs = {}
    json_data = {}
    if device_os is not None:
        set_nested(json_data, ["deviceOS"], device_os)
    if device_type is not None:
        set_nested(json_data, ["deviceType"], device_type)
    if duration is not None:
        set_nested(json_data, ["duration"], duration)
    for field in unset:
        set_nested(
            json_data,
            {"device-os": ["deviceOS"], "device-type": ["deviceType"]}[field.value],
            None,
        )
    session_create_dto = SessionCreateDto.model_validate(json_data)
    kwargs["session_create_dto"] = session_create_dto
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.sessions.create_session, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command("delete-all-sessions", deprecated=False, rich_help_panel="API commands")
def delete_all_sessions(
    ctx: typer.Context,
) -> None:
    """Delete all sessions

    [link=https://api.immich.app/endpoints/sessions/deleteAllSessions]Immich API documentation[/link]
    """
    kwargs = {}
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.sessions.delete_all_sessions, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command("delete-session", deprecated=False, rich_help_panel="API commands")
def delete_session(
    ctx: typer.Context,
    id: UUID = typer.Argument(..., help=r""""""),
) -> None:
    """Delete a session

    [link=https://api.immich.app/endpoints/sessions/deleteSession]Immich API documentation[/link]
    """
    kwargs = {}
    kwargs["id"] = id
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.sessions.delete_session, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command("get-sessions", deprecated=False, rich_help_panel="API commands")
def get_sessions(
    ctx: typer.Context,
) -> None:
    """Retrieve sessions

    [link=https://api.immich.app/endpoints/sessions/getSessions]Immich API documentation[/link]
    """
    kwargs = {}
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.sessions.get_sessions, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command("lock-session", deprecated=False, rich_help_panel="API commands")
def lock_session(
    ctx: typer.Context,
    id: UUID = typer.Argument(..., help=r""""""),
) -> None:
    """Lock a session

    [link=https://api.immich.app/endpoints/sessions/lockSession]Immich API documentation[/link]
    """
    kwargs = {}
    kwargs["id"] = id
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.sessions.lock_session, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command("update-session", deprecated=False, rich_help_panel="API commands")
def update_session(
    ctx: typer.Context,
    id: UUID = typer.Argument(..., help=r""""""),
    is_pending_sync_reset: Literal["true", "false"] | None = typer.Option(
        None, "--is-pending-sync-reset", help=r"""Reset pending sync state"""
    ),
) -> None:
    """Update a session

    [link=https://api.immich.app/endpoints/sessions/updateSession]Immich API documentation[/link]
    """
    kwargs = {}
    json_data = {}
    kwargs["id"] = id
    if is_pending_sync_reset is not None:
        set_nested(
            json_data, ["isPendingSyncReset"], is_pending_sync_reset.lower() == "true"
        )
    session_update_dto = SessionUpdateDto.model_validate(json_data)
    kwargs["session_update_dto"] = session_update_dto
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.sessions.update_session, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)
