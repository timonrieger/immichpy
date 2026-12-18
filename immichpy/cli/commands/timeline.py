"""Generated CLI commands for Timeline tag (auto-generated, do not edit)."""

from __future__ import annotations

from typing import TYPE_CHECKING, Literal
from uuid import UUID

import typer

if TYPE_CHECKING:
    from immichpy import AsyncClient

from immichpy.cli.runtime import print_response, run_command
from immichpy.client.generated.models import AssetOrder, AssetOrderBy, AssetVisibility

app = typer.Typer(
    help="""Specialized endpoints related to the timeline implementation used in the web application. External applications or tools should not use or rely on these endpoints, as they are subject to change without notice.\n\n[link=https://api.immich.app/endpoints/timeline]Immich API documentation[/link]"""
)


@app.command("get-time-bucket", deprecated=False, rich_help_panel="API commands")
def get_time_bucket(
    ctx: typer.Context,
    album_id: UUID | None = typer.Option(
        None, "--album-id", help=r"""Filter assets belonging to a specific album"""
    ),
    bbox: str | None = typer.Option(
        None,
        "--bbox",
        help=r"""Bounding box coordinates as west,south,east,north (WGS84)

Example: 11.075683,49.416711,11.117589,49.454875""",
    ),
    has_coordinates: Literal["true", "false"] | None = typer.Option(
        None,
        "--has-coordinates",
        help=r"""Filter by GPS coordinates (true for assets with coordinates only, false for assets without)""",
    ),
    is_favorite: Literal["true", "false"] | None = typer.Option(
        None,
        "--is-favorite",
        help=r"""Filter by favorite status (true for favorites only, false for non-favorites only)""",
    ),
    is_trashed: Literal["true", "false"] | None = typer.Option(
        None,
        "--is-trashed",
        help=r"""Filter by trash status (true for trashed assets only, false for non-trashed only)""",
    ),
    key: str | None = typer.Option(None, "--key", help=r""""""),
    order: AssetOrder | None = typer.Option(
        None,
        "--order",
        help=r"""Sort order for assets within time buckets (ASC for oldest first, DESC for newest first)""",
    ),
    order_by: AssetOrderBy | None = typer.Option(
        None,
        "--order-by",
        help=r"""Date to group and order assets by (takenAt for date taken, createdAt for date added to Immich)""",
    ),
    person_id: UUID | None = typer.Option(
        None,
        "--person-id",
        help=r"""Filter assets containing a specific person (face recognition)""",
    ),
    slug: str | None = typer.Option(None, "--slug", help=r""""""),
    tag_id: UUID | None = typer.Option(
        None, "--tag-id", help=r"""Filter assets with a specific tag"""
    ),
    time_bucket: str = typer.Option(
        ...,
        "--time-bucket",
        help=r"""Time bucket identifier in YYYY-MM-DDT00:00:00.000Z format

Example: 2024-01-01T00:00:00.000Z""",
    ),
    user_id: UUID | None = typer.Option(
        None, "--user-id", help=r"""Filter assets by specific user ID"""
    ),
    visibility: AssetVisibility | None = typer.Option(
        None,
        "--visibility",
        help=r"""Filter by asset visibility status (ARCHIVE, TIMELINE, HIDDEN, LOCKED)""",
    ),
    with_coordinates: Literal["true", "false"] | None = typer.Option(
        None, "--with-coordinates", help=r"""Include location data in the response"""
    ),
    with_partners: Literal["true", "false"] | None = typer.Option(
        None, "--with-partners", help=r"""Include assets shared by partners"""
    ),
    with_stacked: Literal["true", "false"] | None = typer.Option(
        None,
        "--with-stacked",
        help=r"""Include stacked assets in the response. When true, only primary assets from stacks are returned.""",
    ),
) -> None:
    """Get time bucket

    [link=https://api.immich.app/endpoints/timeline/getTimeBucket]Immich API documentation[/link]
    """
    kwargs = {}
    if album_id is not None:
        kwargs["album_id"] = album_id
    if bbox is not None:
        kwargs["bbox"] = bbox
    if has_coordinates is not None:
        kwargs["has_coordinates"] = has_coordinates.lower() == "true"
    if is_favorite is not None:
        kwargs["is_favorite"] = is_favorite.lower() == "true"
    if is_trashed is not None:
        kwargs["is_trashed"] = is_trashed.lower() == "true"
    if key is not None:
        kwargs["key"] = key
    if order is not None:
        kwargs["order"] = order
    if order_by is not None:
        kwargs["order_by"] = order_by
    if person_id is not None:
        kwargs["person_id"] = person_id
    if slug is not None:
        kwargs["slug"] = slug
    if tag_id is not None:
        kwargs["tag_id"] = tag_id
    kwargs["time_bucket"] = time_bucket
    if user_id is not None:
        kwargs["user_id"] = user_id
    if visibility is not None:
        kwargs["visibility"] = visibility
    if with_coordinates is not None:
        kwargs["with_coordinates"] = with_coordinates.lower() == "true"
    if with_partners is not None:
        kwargs["with_partners"] = with_partners.lower() == "true"
    if with_stacked is not None:
        kwargs["with_stacked"] = with_stacked.lower() == "true"
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.timeline.get_time_bucket, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command("get-time-buckets", deprecated=False, rich_help_panel="API commands")
def get_time_buckets(
    ctx: typer.Context,
    album_id: UUID | None = typer.Option(
        None, "--album-id", help=r"""Filter assets belonging to a specific album"""
    ),
    bbox: str | None = typer.Option(
        None,
        "--bbox",
        help=r"""Bounding box coordinates as west,south,east,north (WGS84)

Example: 11.075683,49.416711,11.117589,49.454875""",
    ),
    has_coordinates: Literal["true", "false"] | None = typer.Option(
        None,
        "--has-coordinates",
        help=r"""Filter by GPS coordinates (true for assets with coordinates only, false for assets without)""",
    ),
    is_favorite: Literal["true", "false"] | None = typer.Option(
        None,
        "--is-favorite",
        help=r"""Filter by favorite status (true for favorites only, false for non-favorites only)""",
    ),
    is_trashed: Literal["true", "false"] | None = typer.Option(
        None,
        "--is-trashed",
        help=r"""Filter by trash status (true for trashed assets only, false for non-trashed only)""",
    ),
    key: str | None = typer.Option(None, "--key", help=r""""""),
    order: AssetOrder | None = typer.Option(
        None,
        "--order",
        help=r"""Sort order for assets within time buckets (ASC for oldest first, DESC for newest first)""",
    ),
    order_by: AssetOrderBy | None = typer.Option(
        None,
        "--order-by",
        help=r"""Date to group and order assets by (takenAt for date taken, createdAt for date added to Immich)""",
    ),
    person_id: UUID | None = typer.Option(
        None,
        "--person-id",
        help=r"""Filter assets containing a specific person (face recognition)""",
    ),
    slug: str | None = typer.Option(None, "--slug", help=r""""""),
    tag_id: UUID | None = typer.Option(
        None, "--tag-id", help=r"""Filter assets with a specific tag"""
    ),
    user_id: UUID | None = typer.Option(
        None, "--user-id", help=r"""Filter assets by specific user ID"""
    ),
    visibility: AssetVisibility | None = typer.Option(
        None,
        "--visibility",
        help=r"""Filter by asset visibility status (ARCHIVE, TIMELINE, HIDDEN, LOCKED)""",
    ),
    with_coordinates: Literal["true", "false"] | None = typer.Option(
        None, "--with-coordinates", help=r"""Include location data in the response"""
    ),
    with_partners: Literal["true", "false"] | None = typer.Option(
        None, "--with-partners", help=r"""Include assets shared by partners"""
    ),
    with_stacked: Literal["true", "false"] | None = typer.Option(
        None,
        "--with-stacked",
        help=r"""Include stacked assets in the response. When true, only primary assets from stacks are returned.""",
    ),
) -> None:
    """Get time buckets

    [link=https://api.immich.app/endpoints/timeline/getTimeBuckets]Immich API documentation[/link]
    """
    kwargs = {}
    if album_id is not None:
        kwargs["album_id"] = album_id
    if bbox is not None:
        kwargs["bbox"] = bbox
    if has_coordinates is not None:
        kwargs["has_coordinates"] = has_coordinates.lower() == "true"
    if is_favorite is not None:
        kwargs["is_favorite"] = is_favorite.lower() == "true"
    if is_trashed is not None:
        kwargs["is_trashed"] = is_trashed.lower() == "true"
    if key is not None:
        kwargs["key"] = key
    if order is not None:
        kwargs["order"] = order
    if order_by is not None:
        kwargs["order_by"] = order_by
    if person_id is not None:
        kwargs["person_id"] = person_id
    if slug is not None:
        kwargs["slug"] = slug
    if tag_id is not None:
        kwargs["tag_id"] = tag_id
    if user_id is not None:
        kwargs["user_id"] = user_id
    if visibility is not None:
        kwargs["visibility"] = visibility
    if with_coordinates is not None:
        kwargs["with_coordinates"] = with_coordinates.lower() == "true"
    if with_partners is not None:
        kwargs["with_partners"] = with_partners.lower() == "true"
    if with_stacked is not None:
        kwargs["with_stacked"] = with_stacked.lower() == "true"
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.timeline.get_time_buckets, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)
