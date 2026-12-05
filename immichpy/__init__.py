from typing import TYPE_CHECKING

import immichpy.client.generated as _generated

if TYPE_CHECKING:
    from immichpy.client.generated import *
    from immichpy.client.main import AsyncClient

__all__ = ["AsyncClient"]
__all__ += _generated.__all__

# Hidden from type checkers: a visible module `__getattr__` makes every name
# importable, so misspelled imports would go unreported.
if not TYPE_CHECKING:

    def __getattr__(name: str) -> object:
        from importlib import import_module

        if name == "AsyncClient":
            value = import_module("immichpy.client.main").AsyncClient
        else:
            value = getattr(import_module("immichpy.client.generated"), name)
        globals()[name] = value
        return value
