"""Generated CLI commands for Notifications (admin) tag (auto-generated, do not edit)."""

from __future__ import annotations

from datetime import datetime
from enum import StrEnum
from typing import TYPE_CHECKING
from uuid import UUID

import typer

if TYPE_CHECKING:
    from immichpy import AsyncClient

from immichpy.cli.runtime import (
    parse_datetime,
    parse_json_option,
    print_response,
    run_command,
    set_nested,
)
from immichpy.client.generated.models import (
    AdminConfigAppriseDto,
    AdminConfigSmtpDto,
    EmailTemplate,
    NotificationCreateDto,
    NotificationLevel,
    NotificationType,
    TemplateDto,
)

app = typer.Typer(
    help="""Notification administrative endpoints.\n\n[link=https://api.immich.app/endpoints/notifications-admin]Immich API documentation[/link]"""
)


class CreateNotificationUnset(StrEnum):
    DESCRIPTION = "description"
    READ_AT = "read-at"


@app.command("create-notification", deprecated=False, rich_help_panel="API commands")
def create_notification(
    ctx: typer.Context,
    data: str | None = typer.Option(
        None,
        "--data",
        help=r"""Additional notification data

As a JSON string""",
    ),
    description: str | None = typer.Option(
        None, "--description", help=r"""Notification description"""
    ),
    level: NotificationLevel | None = typer.Option(
        None, "--level", help=r"""Notification level"""
    ),
    read_at: datetime | None = typer.Option(
        None,
        "--read-at",
        help=r"""Date when notification was read

Example: 2024-01-01T00:00:00.000Z""",
        parser=parse_datetime,
        metavar="<ISO 8601>",
    ),
    title: str = typer.Option(..., "--title", help=r"""Notification title"""),
    type: NotificationType | None = typer.Option(
        None, "--type", help=r"""Notification type"""
    ),
    user_id: UUID = typer.Option(
        ..., "--user-id", help=r"""User ID to send notification to"""
    ),
    unset: list[CreateNotificationUnset] = typer.Option(
        [], "--unset", help="Set a field to null, repeat for several"
    ),
) -> None:
    """Create a notification

    [link=https://api.immich.app/endpoints/notifications-admin/createNotification]Immich API documentation[/link]
    """
    kwargs = {}
    json_data = {}
    if data is not None:
        value_data = parse_json_option(data, "--data", ctx=ctx)
        set_nested(json_data, ["data"], value_data)
    if description is not None:
        set_nested(json_data, ["description"], description)
    if level is not None:
        set_nested(json_data, ["level"], level)
    if read_at is not None:
        set_nested(json_data, ["readAt"], read_at)
    set_nested(json_data, ["title"], title)
    if type is not None:
        set_nested(json_data, ["type"], type)
    set_nested(json_data, ["userId"], user_id)
    for field in unset:
        set_nested(
            json_data,
            {"description": ["description"], "read-at": ["readAt"]}[field.value],
            None,
        )
    notification_create_dto = NotificationCreateDto.model_validate(json_data)
    kwargs["notification_create_dto"] = notification_create_dto
    client: AsyncClient = ctx.obj["client"]
    result = run_command(
        client.notifications_admin.create_notification, ctx=ctx, **kwargs
    )
    print_response(result, ctx=ctx)


@app.command(
    "get-notification-template-admin", deprecated=True, rich_help_panel="API commands"
)
def get_notification_template_admin(
    ctx: typer.Context,
    name: str = typer.Argument(..., help=r""""""),
    template: str = typer.Option(..., "--template", help=r"""Template name"""),
) -> None:
    """Render email template

    [link=https://api.immich.app/endpoints/notifications-admin/getNotificationTemplateAdmin]Immich API documentation[/link]
    """
    kwargs = {}
    json_data = {}
    kwargs["name"] = name
    set_nested(json_data, ["template"], template)
    template_dto = TemplateDto.model_validate(json_data)
    kwargs["template_dto"] = template_dto
    client: AsyncClient = ctx.obj["client"]
    result = run_command(
        client.notifications_admin.get_notification_template_admin, ctx=ctx, **kwargs
    )
    print_response(result, ctx=ctx)


@app.command(
    "preview-notification-template-admin",
    deprecated=False,
    rich_help_panel="API commands",
)
def preview_notification_template_admin(
    ctx: typer.Context,
    name: EmailTemplate = typer.Argument(..., help=r""""""),
    template: str = typer.Option(..., "--template", help=r"""Template name"""),
) -> None:
    """Preview email template

    [link=https://api.immich.app/endpoints/notifications-admin/previewNotificationTemplateAdmin]Immich API documentation[/link]
    """
    kwargs = {}
    json_data = {}
    kwargs["name"] = name
    set_nested(json_data, ["template"], template)
    template_dto = TemplateDto.model_validate(json_data)
    kwargs["template_dto"] = template_dto
    client: AsyncClient = ctx.obj["client"]
    result = run_command(
        client.notifications_admin.preview_notification_template_admin,
        ctx=ctx,
        **kwargs,
    )
    print_response(result, ctx=ctx)


@app.command(
    "send-test-apprise-admin", deprecated=False, rich_help_panel="API commands"
)
def send_test_apprise_admin(
    ctx: typer.Context,
    config_id: str = typer.Option(
        ...,
        "--config-id",
        help=r"""Apprise configuration ID the username and password belong to""",
    ),
    enabled: bool = typer.Option(
        ..., "--enabled", help=r"""Whether Apprise notifications are enabled"""
    ),
    password: str = typer.Option(..., "--password", help=r"""Apprise API password"""),
    timeout: int = typer.Option(
        ..., "--timeout", help=r"""Request timeout in seconds""", min=1, max=300
    ),
    url: str = typer.Option(..., "--url", help=r"""Apprise API server URL"""),
    username: str = typer.Option(..., "--username", help=r"""Apprise API username"""),
) -> None:
    """Test Apprise connection

    [link=https://api.immich.app/endpoints/notifications-admin/sendTestAppriseAdmin]Immich API documentation[/link]
    """
    kwargs = {}
    json_data = {}
    set_nested(json_data, ["configId"], config_id)
    set_nested(json_data, ["enabled"], enabled)
    set_nested(json_data, ["password"], password)
    set_nested(json_data, ["timeout"], timeout)
    set_nested(json_data, ["url"], url)
    set_nested(json_data, ["username"], username)
    admin_config_apprise_dto = AdminConfigAppriseDto.model_validate(json_data)
    kwargs["admin_config_apprise_dto"] = admin_config_apprise_dto
    client: AsyncClient = ctx.obj["client"]
    result = run_command(
        client.notifications_admin.send_test_apprise_admin, ctx=ctx, **kwargs
    )
    print_response(result, ctx=ctx)


@app.command("send-test-email-admin", deprecated=False, rich_help_panel="API commands")
def send_test_email_admin(
    ctx: typer.Context,
    enabled: bool = typer.Option(
        ..., "--enabled", help=r"""Whether SMTP email notifications are enabled"""
    ),
    from_: str = typer.Option(..., "--from", help=r"""Email address to send from"""),
    reply_to: str = typer.Option(
        ..., "--reply-to", help=r"""Email address for replies"""
    ),
    transport_host: str = typer.Option(
        ..., "--transport-host", help=r"""SMTP server hostname"""
    ),
    transport_ignore_cert: bool = typer.Option(
        ...,
        "--transport-ignore-cert",
        help=r"""Whether to ignore SSL certificate errors""",
    ),
    transport_password: str = typer.Option(
        ..., "--transport-password", help=r"""SMTP password"""
    ),
    transport_port: int = typer.Option(
        ..., "--transport-port", help=r"""SMTP server port""", min=0, max=65535
    ),
    transport_secure: bool = typer.Option(
        ...,
        "--transport-secure",
        help=r"""Whether to use secure connection (TLS/SSL)""",
    ),
    transport_username: str = typer.Option(
        ..., "--transport-username", help=r"""SMTP username"""
    ),
) -> None:
    """Send test email

    [link=https://api.immich.app/endpoints/notifications-admin/sendTestEmailAdmin]Immich API documentation[/link]
    """
    kwargs = {}
    json_data = {}
    set_nested(json_data, ["enabled"], enabled)
    set_nested(json_data, ["from"], from_)
    set_nested(json_data, ["replyTo"], reply_to)
    set_nested(json_data, ["transport", "host"], transport_host)
    set_nested(json_data, ["transport", "ignoreCert"], transport_ignore_cert)
    set_nested(json_data, ["transport", "password"], transport_password)
    set_nested(json_data, ["transport", "port"], transport_port)
    set_nested(json_data, ["transport", "secure"], transport_secure)
    set_nested(json_data, ["transport", "username"], transport_username)
    admin_config_smtp_dto = AdminConfigSmtpDto.model_validate(json_data)
    kwargs["admin_config_smtp_dto"] = admin_config_smtp_dto
    client: AsyncClient = ctx.obj["client"]
    result = run_command(
        client.notifications_admin.send_test_email_admin, ctx=ctx, **kwargs
    )
    print_response(result, ctx=ctx)
