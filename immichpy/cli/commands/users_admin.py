"""Generated CLI commands for Users (admin) tag (auto-generated, do not edit)."""

from __future__ import annotations

from enum import StrEnum
from typing import TYPE_CHECKING, Literal
from uuid import UUID

import typer

if TYPE_CHECKING:
    from immichpy import AsyncClient

from immichpy.cli.runtime import print_response, run_command, set_nested
from immichpy.client.generated.models import (
    AssetOrder,
    AssetVisibility,
    CalendarHeatmapType,
    PersonUpdateStrategy,
    UserAdminCreateDto,
    UserAdminDeleteDto,
    UserAdminUpdateDto,
    UserAvatarColor,
    UserPreferencesUpdateDto,
)

app = typer.Typer(
    help="""Administrative endpoints for managing users, including creating, updating, deleting, and restoring users. Also includes endpoints for resetting passwords and PIN codes.\n\n[link=https://api.immich.app/endpoints/users-admin]Immich API documentation[/link]"""
)


class CreateUserAdminUnset(StrEnum):
    AVATAR_COLOR = "avatar-color"
    NAME = "name"
    PIN_CODE = "pin-code"
    QUOTA_SIZE_IN_BYTES = "quota-size-in-bytes"
    STORAGE_LABEL = "storage-label"


@app.command("create-user-admin", deprecated=False, rich_help_panel="API commands")
def create_user_admin(
    ctx: typer.Context,
    avatar_color: UserAvatarColor | None = typer.Option(
        None, "--avatar-color", help=r"""User avatar color"""
    ),
    email: str = typer.Option(..., "--email", help=r"""User email"""),
    is_admin: Literal["true", "false"] | None = typer.Option(
        None, "--is-admin", help=r"""Grant admin privileges"""
    ),
    name: str = typer.Option(..., "--name", help=r"""User name"""),
    notify: Literal["true", "false"] | None = typer.Option(
        None, "--notify", help=r"""Send notification email"""
    ),
    password: str | None = typer.Option(
        None, "--password", help=r"""User password (required unless OAuth is enabled)"""
    ),
    pin_code: str | None = typer.Option(
        None,
        "--pin-code",
        help=r"""PIN code

Example: 123456""",
    ),
    quota_size_in_bytes: int | None = typer.Option(
        None,
        "--quota-size-in-bytes",
        help=r"""Storage quota in bytes""",
        min=0,
        max=9007199254740991,
    ),
    should_change_password: Literal["true", "false"] | None = typer.Option(
        None,
        "--should-change-password",
        help=r"""Require password change on next login""",
    ),
    storage_label: str | None = typer.Option(
        None, "--storage-label", help=r"""Storage label"""
    ),
    unset: list[CreateUserAdminUnset] = typer.Option(
        [], "--unset", help="Set a field to null, repeat for several"
    ),
) -> None:
    """Create a user

    [link=https://api.immich.app/endpoints/users-admin/createUserAdmin]Immich API documentation[/link]
    """
    kwargs = {}
    json_data = {}
    if avatar_color is not None:
        set_nested(json_data, ["avatarColor"], avatar_color)
    set_nested(json_data, ["email"], email)
    if is_admin is not None:
        set_nested(json_data, ["isAdmin"], is_admin.lower() == "true")
    set_nested(json_data, ["name"], name)
    if notify is not None:
        set_nested(json_data, ["notify"], notify.lower() == "true")
    if password is not None:
        set_nested(json_data, ["password"], password)
    if pin_code is not None:
        set_nested(json_data, ["pinCode"], pin_code)
    if quota_size_in_bytes is not None:
        set_nested(json_data, ["quotaSizeInBytes"], quota_size_in_bytes)
    if should_change_password is not None:
        set_nested(
            json_data,
            ["shouldChangePassword"],
            should_change_password.lower() == "true",
        )
    if storage_label is not None:
        set_nested(json_data, ["storageLabel"], storage_label)
    for field in unset:
        set_nested(
            json_data,
            {
                "avatar-color": ["avatarColor"],
                "name": ["name"],
                "pin-code": ["pinCode"],
                "quota-size-in-bytes": ["quotaSizeInBytes"],
                "storage-label": ["storageLabel"],
            }[field.value],
            None,
        )
    user_admin_create_dto = UserAdminCreateDto.model_validate(json_data)
    kwargs["user_admin_create_dto"] = user_admin_create_dto
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.users_admin.create_user_admin, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command("delete-user-admin", deprecated=False, rich_help_panel="API commands")
def delete_user_admin(
    ctx: typer.Context,
    id: UUID = typer.Argument(..., help=r""""""),
    force: Literal["true", "false"] | None = typer.Option(
        None, "--force", help=r"""Force delete even if user has assets"""
    ),
) -> None:
    """Delete a user

    [link=https://api.immich.app/endpoints/users-admin/deleteUserAdmin]Immich API documentation[/link]
    """
    kwargs = {}
    json_data = {}
    kwargs["id"] = id
    if force is not None:
        set_nested(json_data, ["force"], force.lower() == "true")
    user_admin_delete_dto = UserAdminDeleteDto.model_validate(json_data)
    kwargs["user_admin_delete_dto"] = user_admin_delete_dto
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.users_admin.delete_user_admin, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command("get-user-admin", deprecated=False, rich_help_panel="API commands")
def get_user_admin(
    ctx: typer.Context,
    id: UUID = typer.Argument(..., help=r""""""),
) -> None:
    """Retrieve a user

    [link=https://api.immich.app/endpoints/users-admin/getUserAdmin]Immich API documentation[/link]
    """
    kwargs = {}
    kwargs["id"] = id
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.users_admin.get_user_admin, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command(
    "get-user-calendar-heatmap-admin", deprecated=False, rich_help_panel="API commands"
)
def get_user_calendar_heatmap_admin(
    ctx: typer.Context,
    id: UUID = typer.Argument(..., help=r""""""),
    var_from: str | None = typer.Option(
        None,
        "--from",
        help=r"""Start date in UTC

Example: 2024-01-01""",
    ),
    to: str | None = typer.Option(
        None,
        "--to",
        help=r"""End date in UTC

Example: 2024-01-01""",
    ),
    type: CalendarHeatmapType | None = typer.Option(None, "--type", help=r""""""),
) -> None:
    """Retrieve calendar heatmap activity

    [link=https://api.immich.app/endpoints/users-admin/getUserCalendarHeatmapAdmin]Immich API documentation[/link]
    """
    kwargs = {}
    if var_from is not None:
        kwargs["var_from"] = var_from
    kwargs["id"] = id
    if to is not None:
        kwargs["to"] = to
    if type is not None:
        kwargs["type"] = type
    client: AsyncClient = ctx.obj["client"]
    result = run_command(
        client.users_admin.get_user_calendar_heatmap_admin, ctx=ctx, **kwargs
    )
    print_response(result, ctx=ctx)


@app.command(
    "get-user-preferences-admin", deprecated=False, rich_help_panel="API commands"
)
def get_user_preferences_admin(
    ctx: typer.Context,
    id: UUID = typer.Argument(..., help=r""""""),
) -> None:
    """Retrieve user preferences

    [link=https://api.immich.app/endpoints/users-admin/getUserPreferencesAdmin]Immich API documentation[/link]
    """
    kwargs = {}
    kwargs["id"] = id
    client: AsyncClient = ctx.obj["client"]
    result = run_command(
        client.users_admin.get_user_preferences_admin, ctx=ctx, **kwargs
    )
    print_response(result, ctx=ctx)


@app.command(
    "get-user-sessions-admin", deprecated=False, rich_help_panel="API commands"
)
def get_user_sessions_admin(
    ctx: typer.Context,
    id: UUID = typer.Argument(..., help=r""""""),
) -> None:
    """Retrieve user sessions

    [link=https://api.immich.app/endpoints/users-admin/getUserSessionsAdmin]Immich API documentation[/link]
    """
    kwargs = {}
    kwargs["id"] = id
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.users_admin.get_user_sessions_admin, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command(
    "get-user-statistics-admin", deprecated=False, rich_help_panel="API commands"
)
def get_user_statistics_admin(
    ctx: typer.Context,
    id: UUID = typer.Argument(..., help=r""""""),
    is_favorite: Literal["true", "false"] | None = typer.Option(
        None, "--is-favorite", help=r"""Filter by favorite status"""
    ),
    is_trashed: Literal["true", "false"] | None = typer.Option(
        None, "--is-trashed", help=r"""Filter by trash status"""
    ),
    visibility: AssetVisibility | None = typer.Option(
        None, "--visibility", help=r""""""
    ),
) -> None:
    """Retrieve user statistics

    [link=https://api.immich.app/endpoints/users-admin/getUserStatisticsAdmin]Immich API documentation[/link]
    """
    kwargs = {}
    kwargs["id"] = id
    if is_favorite is not None:
        kwargs["is_favorite"] = is_favorite.lower() == "true"
    if is_trashed is not None:
        kwargs["is_trashed"] = is_trashed.lower() == "true"
    if visibility is not None:
        kwargs["visibility"] = visibility
    client: AsyncClient = ctx.obj["client"]
    result = run_command(
        client.users_admin.get_user_statistics_admin, ctx=ctx, **kwargs
    )
    print_response(result, ctx=ctx)


@app.command("restore-user-admin", deprecated=False, rich_help_panel="API commands")
def restore_user_admin(
    ctx: typer.Context,
    id: UUID = typer.Argument(..., help=r""""""),
) -> None:
    """Restore a deleted user

    [link=https://api.immich.app/endpoints/users-admin/restoreUserAdmin]Immich API documentation[/link]
    """
    kwargs = {}
    kwargs["id"] = id
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.users_admin.restore_user_admin, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command("search-users-admin", deprecated=False, rich_help_panel="API commands")
def search_users_admin(
    ctx: typer.Context,
    id: UUID | None = typer.Option(None, "--id", help=r"""User ID filter"""),
    with_deleted: Literal["true", "false"] | None = typer.Option(
        None, "--with-deleted", help=r"""Include deleted users"""
    ),
) -> None:
    """Search users

    [link=https://api.immich.app/endpoints/users-admin/searchUsersAdmin]Immich API documentation[/link]
    """
    kwargs = {}
    if id is not None:
        kwargs["id"] = id
    if with_deleted is not None:
        kwargs["with_deleted"] = with_deleted.lower() == "true"
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.users_admin.search_users_admin, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


class UpdateUserAdminUnset(StrEnum):
    AVATAR_COLOR = "avatar-color"
    NAME = "name"
    PIN_CODE = "pin-code"
    QUOTA_SIZE_IN_BYTES = "quota-size-in-bytes"
    STORAGE_LABEL = "storage-label"


@app.command("update-user-admin", deprecated=False, rich_help_panel="API commands")
def update_user_admin(
    ctx: typer.Context,
    id: UUID = typer.Argument(..., help=r""""""),
    avatar_color: UserAvatarColor | None = typer.Option(
        None, "--avatar-color", help=r"""User avatar color"""
    ),
    email: str | None = typer.Option(None, "--email", help=r"""User email"""),
    is_admin: Literal["true", "false"] | None = typer.Option(
        None, "--is-admin", help=r"""Grant admin privileges"""
    ),
    name: str | None = typer.Option(None, "--name", help=r"""User name"""),
    password: str | None = typer.Option(None, "--password", help=r"""User password"""),
    pin_code: str | None = typer.Option(
        None,
        "--pin-code",
        help=r"""PIN code

Example: 123456""",
    ),
    quota_size_in_bytes: int | None = typer.Option(
        None,
        "--quota-size-in-bytes",
        help=r"""Storage quota in bytes""",
        min=0,
        max=9007199254740991,
    ),
    should_change_password: Literal["true", "false"] | None = typer.Option(
        None,
        "--should-change-password",
        help=r"""Require password change on next login""",
    ),
    storage_label: str | None = typer.Option(
        None, "--storage-label", help=r"""Storage label"""
    ),
    unset: list[UpdateUserAdminUnset] = typer.Option(
        [], "--unset", help="Set a field to null, repeat for several"
    ),
) -> None:
    """Update a user

    [link=https://api.immich.app/endpoints/users-admin/updateUserAdmin]Immich API documentation[/link]
    """
    kwargs = {}
    json_data = {}
    kwargs["id"] = id
    if avatar_color is not None:
        set_nested(json_data, ["avatarColor"], avatar_color)
    if email is not None:
        set_nested(json_data, ["email"], email)
    if is_admin is not None:
        set_nested(json_data, ["isAdmin"], is_admin.lower() == "true")
    if name is not None:
        set_nested(json_data, ["name"], name)
    if password is not None:
        set_nested(json_data, ["password"], password)
    if pin_code is not None:
        set_nested(json_data, ["pinCode"], pin_code)
    if quota_size_in_bytes is not None:
        set_nested(json_data, ["quotaSizeInBytes"], quota_size_in_bytes)
    if should_change_password is not None:
        set_nested(
            json_data,
            ["shouldChangePassword"],
            should_change_password.lower() == "true",
        )
    if storage_label is not None:
        set_nested(json_data, ["storageLabel"], storage_label)
    for field in unset:
        set_nested(
            json_data,
            {
                "avatar-color": ["avatarColor"],
                "name": ["name"],
                "pin-code": ["pinCode"],
                "quota-size-in-bytes": ["quotaSizeInBytes"],
                "storage-label": ["storageLabel"],
            }[field.value],
            None,
        )
    user_admin_update_dto = UserAdminUpdateDto.model_validate(json_data)
    kwargs["user_admin_update_dto"] = user_admin_update_dto
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.users_admin.update_user_admin, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command(
    "update-user-preferences-admin", deprecated=False, rich_help_panel="API commands"
)
def update_user_preferences_admin(
    ctx: typer.Context,
    id: UUID = typer.Argument(..., help=r""""""),
    albums_default_asset_order: AssetOrder | None = typer.Option(
        None, "--albums-default-asset-order", help=r"""Asset sort order"""
    ),
    apprise_notifications_album_invite: Literal["true", "false"] | None = typer.Option(
        None,
        "--apprise-notifications-album-invite",
        help=r"""Whether to receive Apprise notifications for album invites""",
    ),
    apprise_notifications_album_update: Literal["true", "false"] | None = typer.Option(
        None,
        "--apprise-notifications-album-update",
        help=r"""Whether to receive Apprise notifications for album updates""",
    ),
    apprise_notifications_enabled: Literal["true", "false"] | None = typer.Option(
        None,
        "--apprise-notifications-enabled",
        help=r"""Whether Apprise notifications are enabled""",
    ),
    apprise_notifications_tag: str | None = typer.Option(
        None,
        "--apprise-notifications-tag",
        help=r"""Tag to notify in that configuration""",
    ),
    apprise_notifications_urls: list[str] | None = typer.Option(
        None, "--apprise-notifications-urls", help=r"""Apprise URLs to notify"""
    ),
    apprise_notifications_use_server_config: Literal["true", "false"]
    | None = typer.Option(
        None,
        "--apprise-notifications-use-server-config",
        help=r"""Whether to notify through the Apprise configuration set by the administrator instead of the URLs""",
    ),
    avatar_color: UserAvatarColor | None = typer.Option(
        None, "--avatar-color", help=r"""User avatar color"""
    ),
    cast_g_cast_enabled: Literal["true", "false"] | None = typer.Option(
        None, "--cast-g-cast-enabled", help=r"""Whether Google Cast is enabled"""
    ),
    download_archive_size: int | None = typer.Option(
        None,
        "--download-archive-size",
        help=r"""Maximum archive size in bytes""",
        min=1,
        max=9007199254740991,
    ),
    download_include_embedded_videos: Literal["true", "false"] | None = typer.Option(
        None,
        "--download-include-embedded-videos",
        help=r"""Whether to include embedded videos in downloads""",
    ),
    email_notifications_album_invite: Literal["true", "false"] | None = typer.Option(
        None,
        "--email-notifications-album-invite",
        help=r"""Whether to receive email notifications for album invites""",
    ),
    email_notifications_album_update: Literal["true", "false"] | None = typer.Option(
        None,
        "--email-notifications-album-update",
        help=r"""Whether to receive email notifications for album updates""",
    ),
    email_notifications_enabled: Literal["true", "false"] | None = typer.Option(
        None,
        "--email-notifications-enabled",
        help=r"""Whether email notifications are enabled""",
    ),
    folders_enabled: Literal["true", "false"] | None = typer.Option(
        None, "--folders-enabled", help=r"""Whether folders are enabled"""
    ),
    folders_sidebar_web: Literal["true", "false"] | None = typer.Option(
        None, "--folders-sidebar-web", help=r"""Whether folders appear in web sidebar"""
    ),
    memories_duration: int | None = typer.Option(
        None,
        "--memories-duration",
        help=r"""Memory duration in seconds""",
        min=1,
        max=9007199254740991,
    ),
    memories_enabled: Literal["true", "false"] | None = typer.Option(
        None, "--memories-enabled", help=r"""Whether memories are enabled"""
    ),
    memories_sidebar_web: Literal["true", "false"] | None = typer.Option(
        None,
        "--memories-sidebar-web",
        help=r"""Whether memories appear in web sidebar""",
    ),
    people_enabled: Literal["true", "false"] | None = typer.Option(
        None, "--people-enabled", help=r"""Whether people are enabled"""
    ),
    people_minimum_faces: int | None = typer.Option(
        None,
        "--people-minimum-faces",
        help=r"""People face threshold""",
        min=1,
        max=9007199254740991,
    ),
    people_sidebar_web: Literal["true", "false"] | None = typer.Option(
        None, "--people-sidebar-web", help=r"""Whether people appear in web sidebar"""
    ),
    people_update_strategy: PersonUpdateStrategy | None = typer.Option(
        None,
        "--people-update-strategy",
        help=r"""Which person records to update when editing a person""",
    ),
    purchase_hide_buy_button_until: str | None = typer.Option(
        None,
        "--purchase-hide-buy-button-until",
        help=r"""Date until which to hide buy button""",
    ),
    purchase_show_support_badge: Literal["true", "false"] | None = typer.Option(
        None, "--purchase-show-support-badge", help=r"""Whether to show support badge"""
    ),
    ratings_enabled: Literal["true", "false"] | None = typer.Option(
        None, "--ratings-enabled", help=r"""Whether ratings are enabled"""
    ),
    recently_added_sidebar_web: Literal["true", "false"] | None = typer.Option(
        None,
        "--recently-added-sidebar-web",
        help=r"""Whether the recently added page appears in the web sidebar""",
    ),
    shared_links_enabled: Literal["true", "false"] | None = typer.Option(
        None, "--shared-links-enabled", help=r"""Whether shared links are enabled"""
    ),
    shared_links_sidebar_web: Literal["true", "false"] | None = typer.Option(
        None,
        "--shared-links-sidebar-web",
        help=r"""Whether shared links appear in web sidebar""",
    ),
    tags_enabled: Literal["true", "false"] | None = typer.Option(
        None, "--tags-enabled", help=r"""Whether tags are enabled"""
    ),
    tags_sidebar_web: Literal["true", "false"] | None = typer.Option(
        None, "--tags-sidebar-web", help=r"""Whether tags appear in web sidebar"""
    ),
) -> None:
    """Update user preferences

    [link=https://api.immich.app/endpoints/users-admin/updateUserPreferencesAdmin]Immich API documentation[/link]
    """
    kwargs = {}
    json_data = {}
    kwargs["id"] = id
    if albums_default_asset_order is not None:
        set_nested(
            json_data, ["albums", "defaultAssetOrder"], albums_default_asset_order
        )
    if apprise_notifications_album_invite is not None:
        set_nested(
            json_data,
            ["appriseNotifications", "albumInvite"],
            apprise_notifications_album_invite.lower() == "true",
        )
    if apprise_notifications_album_update is not None:
        set_nested(
            json_data,
            ["appriseNotifications", "albumUpdate"],
            apprise_notifications_album_update.lower() == "true",
        )
    if apprise_notifications_enabled is not None:
        set_nested(
            json_data,
            ["appriseNotifications", "enabled"],
            apprise_notifications_enabled.lower() == "true",
        )
    if apprise_notifications_tag is not None:
        set_nested(
            json_data, ["appriseNotifications", "tag"], apprise_notifications_tag
        )
    if apprise_notifications_urls is not None:
        set_nested(
            json_data, ["appriseNotifications", "urls"], apprise_notifications_urls
        )
    if apprise_notifications_use_server_config is not None:
        set_nested(
            json_data,
            ["appriseNotifications", "useServerConfig"],
            apprise_notifications_use_server_config.lower() == "true",
        )
    if avatar_color is not None:
        set_nested(json_data, ["avatar", "color"], avatar_color)
    if cast_g_cast_enabled is not None:
        set_nested(
            json_data, ["cast", "gCastEnabled"], cast_g_cast_enabled.lower() == "true"
        )
    if download_archive_size is not None:
        set_nested(json_data, ["download", "archiveSize"], download_archive_size)
    if download_include_embedded_videos is not None:
        set_nested(
            json_data,
            ["download", "includeEmbeddedVideos"],
            download_include_embedded_videos.lower() == "true",
        )
    if email_notifications_album_invite is not None:
        set_nested(
            json_data,
            ["emailNotifications", "albumInvite"],
            email_notifications_album_invite.lower() == "true",
        )
    if email_notifications_album_update is not None:
        set_nested(
            json_data,
            ["emailNotifications", "albumUpdate"],
            email_notifications_album_update.lower() == "true",
        )
    if email_notifications_enabled is not None:
        set_nested(
            json_data,
            ["emailNotifications", "enabled"],
            email_notifications_enabled.lower() == "true",
        )
    if folders_enabled is not None:
        set_nested(json_data, ["folders", "enabled"], folders_enabled.lower() == "true")
    if folders_sidebar_web is not None:
        set_nested(
            json_data, ["folders", "sidebarWeb"], folders_sidebar_web.lower() == "true"
        )
    if memories_duration is not None:
        set_nested(json_data, ["memories", "duration"], memories_duration)
    if memories_enabled is not None:
        set_nested(
            json_data, ["memories", "enabled"], memories_enabled.lower() == "true"
        )
    if memories_sidebar_web is not None:
        set_nested(
            json_data,
            ["memories", "sidebarWeb"],
            memories_sidebar_web.lower() == "true",
        )
    if people_enabled is not None:
        set_nested(json_data, ["people", "enabled"], people_enabled.lower() == "true")
    if people_minimum_faces is not None:
        set_nested(json_data, ["people", "minimumFaces"], people_minimum_faces)
    if people_sidebar_web is not None:
        set_nested(
            json_data, ["people", "sidebarWeb"], people_sidebar_web.lower() == "true"
        )
    if people_update_strategy is not None:
        set_nested(json_data, ["people", "updateStrategy"], people_update_strategy)
    if purchase_hide_buy_button_until is not None:
        set_nested(
            json_data,
            ["purchase", "hideBuyButtonUntil"],
            purchase_hide_buy_button_until,
        )
    if purchase_show_support_badge is not None:
        set_nested(
            json_data,
            ["purchase", "showSupportBadge"],
            purchase_show_support_badge.lower() == "true",
        )
    if ratings_enabled is not None:
        set_nested(json_data, ["ratings", "enabled"], ratings_enabled.lower() == "true")
    if recently_added_sidebar_web is not None:
        set_nested(
            json_data,
            ["recentlyAdded", "sidebarWeb"],
            recently_added_sidebar_web.lower() == "true",
        )
    if shared_links_enabled is not None:
        set_nested(
            json_data,
            ["sharedLinks", "enabled"],
            shared_links_enabled.lower() == "true",
        )
    if shared_links_sidebar_web is not None:
        set_nested(
            json_data,
            ["sharedLinks", "sidebarWeb"],
            shared_links_sidebar_web.lower() == "true",
        )
    if tags_enabled is not None:
        set_nested(json_data, ["tags", "enabled"], tags_enabled.lower() == "true")
    if tags_sidebar_web is not None:
        set_nested(
            json_data, ["tags", "sidebarWeb"], tags_sidebar_web.lower() == "true"
        )
    user_preferences_update_dto = UserPreferencesUpdateDto.model_validate(json_data)
    kwargs["user_preferences_update_dto"] = user_preferences_update_dto
    client: AsyncClient = ctx.obj["client"]
    result = run_command(
        client.users_admin.update_user_preferences_admin, ctx=ctx, **kwargs
    )
    print_response(result, ctx=ctx)
