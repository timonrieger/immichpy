"""Generated CLI commands for Upload tag (auto-generated, do not edit)."""

from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING
from uuid import UUID

import typer

if TYPE_CHECKING:
    from immichpy import AsyncClient

from immichpy.cli.runtime import print_response, run_command, set_nested

app = typer.Typer(
    help="""Endpoints for resumable uploads, which transfer an asset over one or more requests and can continue after an interruption.\n\n[link=https://api.immich.app/endpoints/upload]Immich API documentation[/link]"""
)


@app.command("cancel-upload", deprecated=False, rich_help_panel="API commands")
def cancel_upload(
    ctx: typer.Context,
    id: UUID = typer.Argument(..., help=r""""""),
    key: str | None = typer.Option(None, "--key", help=r""""""),
    slug: str | None = typer.Option(None, "--slug", help=r""""""),
) -> None:
    """Cancel an upload

    [link=https://api.immich.app/endpoints/upload/cancelUpload]Immich API documentation[/link]
    """
    kwargs = {}
    kwargs["id"] = id
    if key is not None:
        kwargs["key"] = key
    if slug is not None:
        kwargs["slug"] = slug
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.upload.cancel_upload, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command("get-upload-options", deprecated=False, rich_help_panel="API commands")
def get_upload_options(
    ctx: typer.Context,
) -> None:
    """Get upload options

    [link=https://api.immich.app/endpoints/upload/getUploadOptions]Immich API documentation[/link]
    """
    kwargs = {}
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.upload.get_upload_options, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command("get-upload-status", deprecated=False, rich_help_panel="API commands")
def get_upload_status(
    ctx: typer.Context,
    id: UUID = typer.Argument(..., help=r""""""),
    key: str | None = typer.Option(None, "--key", help=r""""""),
    slug: str | None = typer.Option(None, "--slug", help=r""""""),
) -> None:
    """Get upload status

    [link=https://api.immich.app/endpoints/upload/getUploadStatus]Immich API documentation[/link]
    """
    kwargs = {}
    kwargs["id"] = id
    if key is not None:
        kwargs["key"] = key
    if slug is not None:
        kwargs["slug"] = slug
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.upload.get_upload_status, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command("resume-upload", deprecated=False, rich_help_panel="API commands")
def resume_upload(
    ctx: typer.Context,
    id: UUID = typer.Argument(..., help=r""""""),
    body: Path | None = typer.Option(None, "--body", help=r"""""", exists=True),
    key: str | None = typer.Option(None, "--key", help=r""""""),
    slug: str | None = typer.Option(None, "--slug", help=r""""""),
    upload_complete: str = typer.Option(
        ...,
        "--upload-complete",
        help=r"""Structured boolean indicating whether this request completes the file.""",
    ),
    upload_length: int | None = typer.Option(
        None, "--upload-length", help=r"""""", min=0
    ),
    upload_offset: int = typer.Option(
        ...,
        "--upload-offset",
        help=r"""Non-negative byte offset indicating the starting position of the data in the request body within the entire file.""",
        min=0,
    ),
) -> None:
    """Resume an upload

    [link=https://api.immich.app/endpoints/upload/resumeUpload]Immich API documentation[/link]
    """
    kwargs = {}
    json_data = {}
    kwargs["id"] = id
    if key is not None:
        kwargs["key"] = key
    if slug is not None:
        kwargs["slug"] = slug
    if upload_complete is not None:
        kwargs["upload_complete"] = upload_complete
    if upload_length is not None:
        kwargs["upload_length"] = upload_length
    if upload_offset is not None:
        kwargs["upload_offset"] = upload_offset
    if body is not None:
        set_nested(json_data, ["body"], (body.name, body.read_bytes()))
    kwargs.update(json_data)
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.upload.resume_upload, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command("start-upload", deprecated=False, rich_help_panel="API commands")
def start_upload(
    ctx: typer.Context,
    body: Path | None = typer.Option(None, "--body", help=r"""""", exists=True),
    key: str | None = typer.Option(None, "--key", help=r""""""),
    repr_digest: str = typer.Option(
        ...,
        "--repr-digest",
        help=r"""RFC 9651 structured dictionary containing an `sha` (bytesequence) checksum used to detect duplicate files and validate data integrity.""",
    ),
    slug: str | None = typer.Option(None, "--slug", help=r""""""),
    upload_complete: str | None = typer.Option(
        None,
        "--upload-complete",
        help=r"""Structured boolean indicating whether this request completes the file.""",
    ),
    upload_draft_interop_version: int | None = typer.Option(
        None,
        "--upload-draft-interop-version",
        help=r"""Indicates the draft version of the RUFH protocol implemented by the client. Clients of the final RFC omit it.""",
        min=6,
        max=11,
    ),
    upload_length: int | None = typer.Option(
        None, "--upload-length", help=r"""""", min=0
    ),
    x_immich_asset_data: str = typer.Option(
        ...,
        "--x-immich-asset-data",
        help=r'''RFC 9651 structured dictionary with the keys of UploadAssetData

Example: original-file-name="photo.jpg", file-created-at="2024-01-01T00:00:00Z", file-modified-at="2024-01-01T00:00:00Z"''',
    ),
) -> None:
    """Start an upload

    [link=https://api.immich.app/endpoints/upload/startUpload]Immich API documentation[/link]
    """
    kwargs = {}
    json_data = {}
    if key is not None:
        kwargs["key"] = key
    if repr_digest is not None:
        kwargs["repr_digest"] = repr_digest
    if slug is not None:
        kwargs["slug"] = slug
    if upload_complete is not None:
        kwargs["upload_complete"] = upload_complete
    if upload_draft_interop_version is not None:
        kwargs["upload_draft_interop_version"] = upload_draft_interop_version
    if upload_length is not None:
        kwargs["upload_length"] = upload_length
    if x_immich_asset_data is not None:
        kwargs["x_immich_asset_data"] = x_immich_asset_data
    if body is not None:
        set_nested(json_data, ["body"], (body.name, body.read_bytes()))
    kwargs.update(json_data)
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.upload.start_upload, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)


@app.command("upload-sidecar", deprecated=False, rich_help_panel="API commands")
def upload_sidecar(
    ctx: typer.Context,
    id: UUID = typer.Argument(..., help=r""""""),
    body: Path = typer.Option(..., "--body", help=r"""""", exists=True),
    key: str | None = typer.Option(None, "--key", help=r""""""),
    slug: str | None = typer.Option(None, "--slug", help=r""""""),
) -> None:
    """Upload a sidecar

    [link=https://api.immich.app/endpoints/upload/uploadSidecar]Immich API documentation[/link]
    """
    kwargs = {}
    json_data = {}
    kwargs["id"] = id
    if key is not None:
        kwargs["key"] = key
    if slug is not None:
        kwargs["slug"] = slug
    kwargs["body"] = (body.name, body.read_bytes())
    kwargs.update(json_data)
    client: AsyncClient = ctx.obj["client"]
    result = run_command(client.upload.upload_sidecar, ctx=ctx, **kwargs)
    print_response(result, ctx=ctx)
