from immichpy.client.generated.api.upload_api import UploadApi
from immichpy.client.generated.api_client import ApiClient


def test_integer_header_is_sent_as_string() -> None:
    """Integer header params become strings, because aiohttp only sends string header values."""
    api = UploadApi(ApiClient())
    _, _, headers, _, _ = api._start_upload_serialize(
        repr_digest="sha=:AAAAAAAAAAAAAAAAAAAAAAAAAAA=:",
        x_immich_asset_data='original-file-name="photo.jpg"',
        key=None,
        slug=None,
        upload_complete="?1",
        upload_draft_interop_version=8,
        upload_length=5,
        body=b"hello",
        _request_auth=None,
        _content_type=None,
        _headers=None,
        _host_index=0,
    )

    assert headers["upload-length"] == "5"
    assert headers["upload-draft-interop-version"] == "8"
