"""Generated CLI commands for Tags tag (auto-generated, do not edit)."""

from __future__ import annotations

from enum import StrEnum
from typing import TYPE_CHECKING
from uuid import UUID

import typer

if TYPE_CHECKING:
    from immichpy import AsyncClient

from immichpy.cli.runtime import print_response, run_command, set_nested
from immichpy.client.generated.models import (
    BulkIdsDto,
    TagBulkAssetsDto,
    TagCreateDto,
    TagsForAssetsDto,
    TagUpdateDto,
    TagUpsertDto,
)

app = typer.Typer(
    help="""A tag is a user-defined label that can be applied to assets for organizational purposes. Tags can also be hierarchical, allowing for parent-child relationships between tags.\n\n[link=https://api.immich.app/endpoints/tags]Immich API documentation[/link]"""
)


@app.command("bulk-tag-assets", deprecated=False, rich_help_panel="API commands")
def bulk_tag_assets(
    ctx: typer.Context,
    asset_ids: list[UUID] = typer.Option(..., "--asset-ids", help=r"""Asset IDs"""),
    tag_ids: list[UUID] = typer.Option(..., "--tag-ids", help=r"""Tag IDs"""),
) -> None:
    """Tag assets

    [link=https://api.immich.app/endpoints/tags/bulkTagAssets]Immich API documentation[/link]
    """
    kwargs = {}
    json_data = {}
    set_nested(json_data, ["assetIds"], asset_ids)
    set_nested(json_data, ["tagIds"], tag_ids)
    tag_bulk_assets_dto = TagBulkAssetsDto.model_validate(json_data)
    kwargs["tag_bulk_assets_dto"] = tag_bulk_assets_dto
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.tags.bulk_tag_assets, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command("bulk-untag-assets", deprecated=False, rich_help_panel="API commands")
def bulk_untag_assets(
    ctx: typer.Context,
    asset_ids: list[UUID] = typer.Option(..., "--asset-ids", help=r"""Asset IDs"""),
    tag_ids: list[UUID] = typer.Option(..., "--tag-ids", help=r"""Tag IDs"""),
) -> None:
    """Untag assets

    [link=https://api.immich.app/endpoints/tags/bulkUntagAssets]Immich API documentation[/link]
    """
    kwargs = {}
    json_data = {}
    set_nested(json_data, ["assetIds"], asset_ids)
    set_nested(json_data, ["tagIds"], tag_ids)
    tag_bulk_assets_dto = TagBulkAssetsDto.model_validate(json_data)
    kwargs["tag_bulk_assets_dto"] = tag_bulk_assets_dto
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.tags.bulk_untag_assets, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


class CreateTagUnset(StrEnum):
    COLOR = "color"
    PARENT_ID = "parent-id"


@app.command("create-tag", deprecated=False, rich_help_panel="API commands")
def create_tag(
    ctx: typer.Context,
    color: str | None = typer.Option(None, "--color", help=r"""Tag color (hex)"""),
    name: str = typer.Option(..., "--name", help=r"""Tag name"""),
    parent_id: UUID | None = typer.Option(
        None, "--parent-id", help=r"""Parent tag ID"""
    ),
    unset: list[CreateTagUnset] = typer.Option(
        [], "--unset", help="Set a field to null, repeat for several"
    ),
) -> None:
    """Create a tag

    [link=https://api.immich.app/endpoints/tags/createTag]Immich API documentation[/link]
    """
    kwargs = {}
    json_data = {}
    if color is not None:
        set_nested(json_data, ["color"], color)
    set_nested(json_data, ["name"], name)
    if parent_id is not None:
        set_nested(json_data, ["parentId"], parent_id)
    for field in unset:
        set_nested(
            json_data,
            {"color": ["color"], "parent-id": ["parentId"]}[field.value],
            None,
        )
    tag_create_dto = TagCreateDto.model_validate(json_data)
    kwargs["tag_create_dto"] = tag_create_dto
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.tags.create_tag, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command("delete-tag", deprecated=False, rich_help_panel="API commands")
def delete_tag(
    ctx: typer.Context,
    id: UUID = typer.Argument(..., help=r""""""),
) -> None:
    """Delete a tag

    [link=https://api.immich.app/endpoints/tags/deleteTag]Immich API documentation[/link]
    """
    kwargs = {}
    kwargs["id"] = id
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.tags.delete_tag, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command("get-all-tags", deprecated=False, rich_help_panel="API commands")
def get_all_tags(
    ctx: typer.Context,
) -> None:
    """Retrieve tags

    [link=https://api.immich.app/endpoints/tags/getAllTags]Immich API documentation[/link]
    """
    kwargs = {}
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.tags.get_all_tags, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command("get-tag-by-id", deprecated=False, rich_help_panel="API commands")
def get_tag_by_id(
    ctx: typer.Context,
    id: UUID = typer.Argument(..., help=r""""""),
) -> None:
    """Retrieve a tag

    [link=https://api.immich.app/endpoints/tags/getTagById]Immich API documentation[/link]
    """
    kwargs = {}
    kwargs["id"] = id
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.tags.get_tag_by_id, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command("query-tags-for-assets", deprecated=False, rich_help_panel="API commands")
def query_tags_for_assets(
    ctx: typer.Context,
    asset_ids: list[UUID] = typer.Option(
        ..., "--asset-ids", help=r"""Asset IDs to retrieve tags for"""
    ),
) -> None:
    """Retrieve tags for assets

    [link=https://api.immich.app/endpoints/tags/queryTagsForAssets]Immich API documentation[/link]
    """
    kwargs = {}
    json_data = {}
    set_nested(json_data, ["assetIds"], asset_ids)
    tags_for_assets_dto = TagsForAssetsDto.model_validate(json_data)
    kwargs["tags_for_assets_dto"] = tags_for_assets_dto
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.tags.query_tags_for_assets, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command("tag-assets", deprecated=False, rich_help_panel="API commands")
def tag_assets(
    ctx: typer.Context,
    id: UUID = typer.Argument(..., help=r""""""),
    ids: list[UUID] = typer.Option(..., "--ids", help=r"""IDs to process"""),
) -> None:
    """Tag assets

    [link=https://api.immich.app/endpoints/tags/tagAssets]Immich API documentation[/link]
    """
    kwargs = {}
    json_data = {}
    kwargs["id"] = id
    set_nested(json_data, ["ids"], ids)
    bulk_ids_dto = BulkIdsDto.model_validate(json_data)
    kwargs["bulk_ids_dto"] = bulk_ids_dto
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.tags.tag_assets, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command("untag-assets", deprecated=False, rich_help_panel="API commands")
def untag_assets(
    ctx: typer.Context,
    id: UUID = typer.Argument(..., help=r""""""),
    ids: list[UUID] = typer.Option(..., "--ids", help=r"""IDs to process"""),
) -> None:
    """Untag assets

    [link=https://api.immich.app/endpoints/tags/untagAssets]Immich API documentation[/link]
    """
    kwargs = {}
    json_data = {}
    kwargs["id"] = id
    set_nested(json_data, ["ids"], ids)
    bulk_ids_dto = BulkIdsDto.model_validate(json_data)
    kwargs["bulk_ids_dto"] = bulk_ids_dto
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.tags.untag_assets, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


class UpdateTagUnset(StrEnum):
    COLOR = "color"


@app.command("update-tag", deprecated=False, rich_help_panel="API commands")
def update_tag(
    ctx: typer.Context,
    id: UUID = typer.Argument(..., help=r""""""),
    color: str | None = typer.Option(None, "--color", help=r"""Tag color (hex)"""),
    name: str | None = typer.Option(None, "--name", help=r"""Tag name"""),
    unset: list[UpdateTagUnset] = typer.Option(
        [], "--unset", help="Set a field to null, repeat for several"
    ),
) -> None:
    """Update a tag

    [link=https://api.immich.app/endpoints/tags/updateTag]Immich API documentation[/link]
    """
    kwargs = {}
    json_data = {}
    kwargs["id"] = id
    if color is not None:
        set_nested(json_data, ["color"], color)
    if name is not None:
        set_nested(json_data, ["name"], name)
    for field in unset:
        set_nested(json_data, {"color": ["color"]}[field.value], None)
    tag_update_dto = TagUpdateDto.model_validate(json_data)
    kwargs["tag_update_dto"] = tag_update_dto
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.tags.update_tag, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command("upsert-tags", deprecated=False, rich_help_panel="API commands")
def upsert_tags(
    ctx: typer.Context,
    tags: list[str] = typer.Option(..., "--tags", help=r"""Tag names to upsert"""),
) -> None:
    """Upsert tags

    [link=https://api.immich.app/endpoints/tags/upsertTags]Immich API documentation[/link]
    """
    kwargs = {}
    json_data = {}
    set_nested(json_data, ["tags"], tags)
    tag_upsert_dto = TagUpsertDto.model_validate(json_data)
    kwargs["tag_upsert_dto"] = tag_upsert_dto
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.tags.upsert_tags, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)
