# Resumable Uploads

Immich can upload an asset over several requests, so large files can be sent in chunks. The endpoints are on [`client.upload`](reference/api/upload_api.md#immichpy.client.generated.api.upload_api.UploadApi) and return their data in response headers, so call them with [`_with_http_info`](response-types.md#serialized-response-with-http-info):

1. **OPTIONS**: get the server's limits, and plan the chunks.
2. **POST**: start the upload with the first chunk.
3. **PATCH**: append the remaining chunks; the last one completes the upload.

```python
from pathlib import Path

from immichpy import AssetMediaResponseDto, AsyncClient


async def upload(
    base_url: str, api_key: str, path: Path, chunk_size: int
) -> AssetMediaResponseDto:
    data = path.read_bytes()  # (1)!
    async with AsyncClient(api_key=api_key, base_url=base_url) as client:
        options = await client.upload.get_upload_options_with_http_info()
        options.headers["Upload-Limit"]  # (2)!

        start = await client.upload.start_upload_with_http_info(
            repr_digest=repr_digest,  # (3)!
            x_immich_asset_data=asset_data,
            upload_complete="?0",
            upload_length=len(data),
            body=data[:chunk_size],
        )  # (4)!
        upload_id = start.headers["Location"].rsplit("/", 1)[-1]  # (5)!

        for offset in range(chunk_size, len(data), chunk_size):
            end = offset + chunk_size
            response = await client.upload.resume_upload_with_http_info(
                upload_id,
                upload_offset=offset,  # (6)!
                upload_complete="?1" if end >= len(data) else "?0",
                body=data[offset:end],
            )
        return response.data
```

1. Stream from disk for large files.
2. Size `chunk_size` within these limits. Parse them with [http-sf](https://pypi.org/project/http-sf/), e.g. into [`AdminConfigUploadDto`](reference/models/admin_config_upload_dto.md).
3. See [`start_upload`](reference/api/upload_api.md#immichpy.client.generated.api.upload_api.UploadApi.start_upload) for the header formats. [http-sf](https://pypi.org/project/http-sf/) serializes them, e.g. from [`UploadAssetData`](reference/models/upload_asset_data.md).
4. A `200` means the upload is already done: the file fit in one request, or it is a duplicate.
5. Keep it to [resume](reference/api/upload_api.md#immichpy.client.generated.api.upload_api.UploadApi.resume_upload) or [cancel](reference/api/upload_api.md#immichpy.client.generated.api.upload_api.UploadApi.cancel_upload).
6. After an interruption, read the offset with [`get_upload_status_with_http_info`](reference/api/upload_api.md#immichpy.client.generated.api.upload_api.UploadApi.get_upload_status_with_http_info).
