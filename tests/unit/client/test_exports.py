import pytest

import immichpy
from immichpy.client import generated


def test_top_level_exports_generated_client() -> None:
    assert set(generated.__all__) <= set(immichpy.__all__)
    mismatched = [
        name
        for name in generated.__all__
        if getattr(immichpy, name) is not getattr(generated, name)
    ]
    assert mismatched == []


def test_unknown_top_level_name_raises_import_error() -> None:
    with pytest.raises(ImportError):
        from immichpy import NoSuchDto  # noqa: F401  # ty: ignore[unresolved-import]
