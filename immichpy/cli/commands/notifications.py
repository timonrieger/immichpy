"""Generated CLI commands for Notifications tag (auto-generated, do not edit)."""

from __future__ import annotations

from datetime import datetime
from enum import StrEnum
from typing import TYPE_CHECKING, Literal
from uuid import UUID

import typer

if TYPE_CHECKING:
    from immichpy import AsyncClient

from immichpy.cli.runtime import parse_datetime, print_response, run_command, set_nested
from immichpy.client.generated.models import (
    NotificationDeleteAllDto,
    NotificationLevel,
    NotificationType,
    NotificationUpdateAllDto,
    NotificationUpdateDto,
)

app = typer.Typer(
    help="""A notification is a specialized message sent to users to inform them of important events. Currently, these notifications are only shown in the Immich web application.\n\n[link=https://api.immich.app/endpoints/notifications]Immich API documentation[/link]"""
)


@app.command("delete-notification", deprecated=False, rich_help_panel="API commands")
def delete_notification(
    ctx: typer.Context,
    id: UUID = typer.Argument(..., help=r""""""),
) -> None:
    """Delete a notification

    [link=https://api.immich.app/endpoints/notifications/deleteNotification]Immich API documentation[/link]
    """
    kwargs = {}
    kwargs["id"] = id
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.notifications.delete_notification, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command("delete-notifications", deprecated=False, rich_help_panel="API commands")
def delete_notifications(
    ctx: typer.Context,
    ids: list[UUID] = typer.Option(
        ..., "--ids", help=r"""Notification IDs to delete"""
    ),
) -> None:
    """Delete notifications

    [link=https://api.immich.app/endpoints/notifications/deleteNotifications]Immich API documentation[/link]
    """
    kwargs = {}
    json_data = {}
    set_nested(json_data, ["ids"], ids)
    notification_delete_all_dto = NotificationDeleteAllDto.model_validate(json_data)
    kwargs["notification_delete_all_dto"] = notification_delete_all_dto
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.notifications.delete_notifications, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command("get-apprise-tags", deprecated=False, rich_help_panel="API commands")
def get_apprise_tags(
    ctx: typer.Context,
) -> None:
    """Retrieve Apprise tags

    [link=https://api.immich.app/endpoints/notifications/getAppriseTags]Immich API documentation[/link]
    """
    kwargs = {}
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.notifications.get_apprise_tags, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command("get-notification", deprecated=False, rich_help_panel="API commands")
def get_notification(
    ctx: typer.Context,
    id: UUID = typer.Argument(..., help=r""""""),
) -> None:
    """Get a notification

    [link=https://api.immich.app/endpoints/notifications/getNotification]Immich API documentation[/link]
    """
    kwargs = {}
    kwargs["id"] = id
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.notifications.get_notification, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command("get-notifications", deprecated=False, rich_help_panel="API commands")
def get_notifications(
    ctx: typer.Context,
    id: UUID | None = typer.Option(None, "--id", help=r"""Filter by notification ID"""),
    level: NotificationLevel | None = typer.Option(None, "--level", help=r""""""),
    type: NotificationType | None = typer.Option(None, "--type", help=r""""""),
    unread: Literal["true", "false"] | None = typer.Option(
        None, "--unread", help=r"""Filter by unread status"""
    ),
) -> None:
    """Retrieve notifications

    [link=https://api.immich.app/endpoints/notifications/getNotifications]Immich API documentation[/link]
    """
    kwargs = {}
    if id is not None:
        kwargs["id"] = id
    if level is not None:
        kwargs["level"] = level
    if type is not None:
        kwargs["type"] = type
    if unread is not None:
        kwargs["unread"] = unread.lower() == "true"
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.notifications.get_notifications, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


class UpdateNotificationUnset(StrEnum):
    READ_AT = "read-at"


@app.command("update-notification", deprecated=False, rich_help_panel="API commands")
def update_notification(
    ctx: typer.Context,
    id: UUID = typer.Argument(..., help=r""""""),
    read_at: datetime | None = typer.Option(
        None,
        "--read-at",
        help=r"""Date when notification was read

Example: 2024-01-01T00:00:00.000Z""",
        parser=parse_datetime,
        metavar="<ISO 8601>",
    ),
    unset: list[UpdateNotificationUnset] = typer.Option(
        [], "--unset", help="Set a field to null, repeat for several"
    ),
) -> None:
    """Update a notification

    [link=https://api.immich.app/endpoints/notifications/updateNotification]Immich API documentation[/link]
    """
    kwargs = {}
    json_data = {}
    kwargs["id"] = id
    if read_at is not None:
        set_nested(json_data, ["readAt"], read_at)
    for field in unset:
        set_nested(json_data, {"read-at": ["readAt"]}[field.value], None)
    notification_update_dto = NotificationUpdateDto.model_validate(json_data)
    kwargs["notification_update_dto"] = notification_update_dto
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.notifications.update_notification, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


class UpdateNotificationsUnset(StrEnum):
    READ_AT = "read-at"


@app.command("update-notifications", deprecated=False, rich_help_panel="API commands")
def update_notifications(
    ctx: typer.Context,
    ids: list[UUID] = typer.Option(
        ..., "--ids", help=r"""Notification IDs to update"""
    ),
    read_at: datetime | None = typer.Option(
        None,
        "--read-at",
        help=r"""Date when notifications were read

Example: 2024-01-01T00:00:00.000Z""",
        parser=parse_datetime,
        metavar="<ISO 8601>",
    ),
    unset: list[UpdateNotificationsUnset] = typer.Option(
        [], "--unset", help="Set a field to null, repeat for several"
    ),
) -> None:
    """Update notifications

    [link=https://api.immich.app/endpoints/notifications/updateNotifications]Immich API documentation[/link]
    """
    kwargs = {}
    json_data = {}
    set_nested(json_data, ["ids"], ids)
    if read_at is not None:
        set_nested(json_data, ["readAt"], read_at)
    for field in unset:
        set_nested(json_data, {"read-at": ["readAt"]}[field.value], None)
    notification_update_all_dto = NotificationUpdateAllDto.model_validate(json_data)
    kwargs["notification_update_all_dto"] = notification_update_all_dto
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.notifications.update_notifications, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)
