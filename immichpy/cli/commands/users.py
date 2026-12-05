"""Generated CLI commands for Users tag (auto-generated, do not edit)."""

from __future__ import annotations

from enum import StrEnum
from pathlib import Path
from typing import TYPE_CHECKING, Literal
from uuid import UUID

import typer

if TYPE_CHECKING:
    from immichpy import AsyncClient

from immichpy.cli.runtime import print_response, run_command, set_nested
from immichpy.client.generated.models import (
    AssetOrder,
    CalendarHeatmapType,
    LicenseKeyDto,
    OnboardingDto,
    PersonUpdateStrategy,
    UserAvatarColor,
    UserPreferencesUpdateDto,
    UserUpdateMeDto,
)

app = typer.Typer(
    help="""Endpoints for viewing and updating the current users, including product key information, profile picture data, onboarding progress, and more.\n\n[link=https://api.immich.app/endpoints/users]Immich API documentation[/link]"""
)


@app.command("create-profile-image", deprecated=False, rich_help_panel="API commands")
def create_profile_image(
    ctx: typer.Context,
    file: Path = typer.Option(
        ..., "--file", help=r"""Profile image file""", exists=True
    ),
) -> None:
    """Create user profile image

    [link=https://api.immich.app/endpoints/users/createProfileImage]Immich API documentation[/link]
    """
    kwargs = {}
    json_data = {}
    kwargs["file"] = (file.name, file.read_bytes())
    kwargs.update(json_data)
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.users.create_profile_image, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command("delete-profile-image", deprecated=False, rich_help_panel="API commands")
def delete_profile_image(
    ctx: typer.Context,
) -> None:
    """Delete user profile image

    [link=https://api.immich.app/endpoints/users/deleteProfileImage]Immich API documentation[/link]
    """
    kwargs = {}
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.users.delete_profile_image, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command("delete-user-license", deprecated=False, rich_help_panel="API commands")
def delete_user_license(
    ctx: typer.Context,
) -> None:
    """Delete user product key

    [link=https://api.immich.app/endpoints/users/deleteUserLicense]Immich API documentation[/link]
    """
    kwargs = {}
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.users.delete_user_license, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command("delete-user-onboarding", deprecated=False, rich_help_panel="API commands")
def delete_user_onboarding(
    ctx: typer.Context,
) -> None:
    """Delete user onboarding

    [link=https://api.immich.app/endpoints/users/deleteUserOnboarding]Immich API documentation[/link]
    """
    kwargs = {}
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.users.delete_user_onboarding, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command(
    "get-my-calendar-heatmap", deprecated=False, rich_help_panel="API commands"
)
def get_my_calendar_heatmap(
    ctx: typer.Context,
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

    [link=https://api.immich.app/endpoints/users/getMyCalendarHeatmap]Immich API documentation[/link]
    """
    kwargs = {}
    if var_from is not None:
        kwargs["var_from"] = var_from
    if to is not None:
        kwargs["to"] = to
    if type is not None:
        kwargs["type"] = type
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.users.get_my_calendar_heatmap, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command("get-my-preferences", deprecated=False, rich_help_panel="API commands")
def get_my_preferences(
    ctx: typer.Context,
) -> None:
    """Get my preferences

    [link=https://api.immich.app/endpoints/users/getMyPreferences]Immich API documentation[/link]
    """
    kwargs = {}
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.users.get_my_preferences, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command("get-my-user", deprecated=False, rich_help_panel="API commands")
def get_my_user(
    ctx: typer.Context,
) -> None:
    """Get current user

    [link=https://api.immich.app/endpoints/users/getMyUser]Immich API documentation[/link]
    """
    kwargs = {}
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.users.get_my_user, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command("get-profile-image", deprecated=False, rich_help_panel="API commands")
def get_profile_image(
    ctx: typer.Context,
    id: UUID = typer.Argument(..., help=r""""""),
) -> None:
    """Retrieve user profile image

    [link=https://api.immich.app/endpoints/users/getProfileImage]Immich API documentation[/link]
    """
    kwargs = {}
    kwargs["id"] = id
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.users.get_profile_image, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command("get-user", deprecated=False, rich_help_panel="API commands")
def get_user(
    ctx: typer.Context,
    id: UUID = typer.Argument(..., help=r""""""),
) -> None:
    """Retrieve a user

    [link=https://api.immich.app/endpoints/users/getUser]Immich API documentation[/link]
    """
    kwargs = {}
    kwargs["id"] = id
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.users.get_user, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command("get-user-license", deprecated=False, rich_help_panel="API commands")
def get_user_license(
    ctx: typer.Context,
) -> None:
    """Retrieve user product key

    [link=https://api.immich.app/endpoints/users/getUserLicense]Immich API documentation[/link]
    """
    kwargs = {}
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.users.get_user_license, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command("get-user-onboarding", deprecated=False, rich_help_panel="API commands")
def get_user_onboarding(
    ctx: typer.Context,
) -> None:
    """Retrieve user onboarding

    [link=https://api.immich.app/endpoints/users/getUserOnboarding]Immich API documentation[/link]
    """
    kwargs = {}
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.users.get_user_onboarding, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command("search-users", deprecated=False, rich_help_panel="API commands")
def search_users(
    ctx: typer.Context,
) -> None:
    """Get all users

    [link=https://api.immich.app/endpoints/users/searchUsers]Immich API documentation[/link]
    """
    kwargs = {}
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.users.search_users, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command("set-user-license", deprecated=False, rich_help_panel="API commands")
def set_user_license(
    ctx: typer.Context,
    activation_key: str = typer.Option(
        ..., "--activation-key", help=r"""Activation key"""
    ),
    license_key: str = typer.Option(
        ...,
        "--license-key",
        help=r"""License key (format: /^IM(SV|CL)(-[\dA-Za-z]{4}){8}$/)""",
    ),
) -> None:
    """Set user product key

    [link=https://api.immich.app/endpoints/users/setUserLicense]Immich API documentation[/link]
    """
    kwargs = {}
    json_data = {}
    set_nested(json_data, ["activationKey"], activation_key)
    set_nested(json_data, ["licenseKey"], license_key)
    license_key_dto = LicenseKeyDto.model_validate(json_data)
    kwargs["license_key_dto"] = license_key_dto
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.users.set_user_license, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command("set-user-onboarding", deprecated=False, rich_help_panel="API commands")
def set_user_onboarding(
    ctx: typer.Context,
    is_onboarded: bool = typer.Option(
        ..., "--is-onboarded", help=r"""Is user onboarded"""
    ),
) -> None:
    """Update user onboarding

    [link=https://api.immich.app/endpoints/users/setUserOnboarding]Immich API documentation[/link]
    """
    kwargs = {}
    json_data = {}
    set_nested(json_data, ["isOnboarded"], is_onboarded)
    onboarding_dto = OnboardingDto.model_validate(json_data)
    kwargs["onboarding_dto"] = onboarding_dto
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.users.set_user_onboarding, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command("update-my-preferences", deprecated=False, rich_help_panel="API commands")
def update_my_preferences(
    ctx: typer.Context,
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
    """Update my preferences

    [link=https://api.immich.app/endpoints/users/updateMyPreferences]Immich API documentation[/link]
    """
    kwargs = {}
    json_data = {}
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
    result = run_command(client.users.update_my_preferences, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


class UpdateMyUserUnset(StrEnum):
    AVATAR_COLOR = "avatar-color"
    NAME = "name"


@app.command("update-my-user", deprecated=False, rich_help_panel="API commands")
def update_my_user(
    ctx: typer.Context,
    avatar_color: UserAvatarColor | None = typer.Option(
        None, "--avatar-color", help=r"""User avatar color"""
    ),
    email: str | None = typer.Option(None, "--email", help=r"""User email"""),
    name: str | None = typer.Option(None, "--name", help=r"""User name"""),
    unset: list[UpdateMyUserUnset] = typer.Option(
        [], "--unset", help="Set a field to null, repeat for several"
    ),
) -> None:
    """Update current user

    [link=https://api.immich.app/endpoints/users/updateMyUser]Immich API documentation[/link]
    """
    kwargs = {}
    json_data = {}
    if avatar_color is not None:
        set_nested(json_data, ["avatarColor"], avatar_color)
    if email is not None:
        set_nested(json_data, ["email"], email)
    if name is not None:
        set_nested(json_data, ["name"], name)
    for field in unset:
        set_nested(
            json_data,
            {"avatar-color": ["avatarColor"], "name": ["name"]}[field.value],
            None,
        )
    user_update_me_dto = UserUpdateMeDto.model_validate(json_data)
    kwargs["user_update_me_dto"] = user_update_me_dto
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.users.update_my_user, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)
