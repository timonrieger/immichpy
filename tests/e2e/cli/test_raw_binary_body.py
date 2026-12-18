"""Test raw binary body → file option sent as the request body works.

This test verifies that commands whose request body is raw binary (no schema
$ref, e.g. application/partial-upload) expose a single `--body` file option,
convert it to a tuple (name, bytes), and send the bytes as the request body.
It also sends integer header params, which the client must send as strings.

Example command tested: start-upload
"""

import asyncio
import base64
import hashlib
import json
from pathlib import Path

import pytest
from typer.testing import CliRunner

from immichpy import AsyncClient
from immichpy.cli.main import app as cli_app
from immichpy.client.generated import (
    AssetBulkDeleteDto,
    AssetMediaResponseDto,
    AssetMediaStatus,
)


@pytest.mark.asyncio
async def test_raw_binary_body(
    runner_with_api_key: CliRunner,
    client_with_api_key: AsyncClient,
    test_image: Path,
) -> None:
    """Test start-upload with the whole file in one request and validate the created asset."""
    data = test_image.read_bytes()
    sha = base64.b64encode(hashlib.sha1(data).digest()).decode()
    result = await asyncio.to_thread(
        runner_with_api_key.invoke,
        cli_app,
        [
            "upload",
            "start-upload",
            "--body",
            str(test_image),
            "--repr-digest",
            f"sha=:{sha}:",
            "--x-immich-asset-data",
            (
                f'original-file-name="{test_image.name}", '
                'file-created-at="2024-01-01T00:00:00Z", '
                'file-modified-at="2024-01-01T00:00:00Z"'
            ),
            "--upload-complete",
            "?1",
            "--upload-length",
            str(len(data)),
            "--upload-draft-interop-version",
            "8",
        ],
    )
    assert result.exit_code == 0, result.stdout + result.stderr
    response = AssetMediaResponseDto.model_validate(json.loads(result.stdout))
    assert response.status == AssetMediaStatus.CREATED
    await client_with_api_key.assets.delete_assets(
        AssetBulkDeleteDto(ids=[response.id], force=True)
    )
