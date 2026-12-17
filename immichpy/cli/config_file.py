from pathlib import Path
from typing import Any

import rtoml

from immichpy.cli import consts


class ConfigKeyError(KeyError):
    """A dot-separated key that cannot be resolved in the config file."""

    def __init__(self, key: str, reason: str) -> None:
        super().__init__(f"Key '{key}' {reason}")

    def __str__(self) -> str:
        return self.args[0]


class ConfigFile:
    """
    The CLI's TOML config file, addressed by dot-separated keys such as
    ``profiles.default.base_url``.

    The file is read on construction; a missing file reads as empty.
    """

    def __init__(self) -> None:
        self.path: Path = consts.CONFIG_FILE
        self._data: dict[str, Any] = (
            rtoml.load(self.path, none_value="") if self.path.exists() else {}
        )

    def get(self, key: str) -> Any:
        """
        Get the value at ``key``.

        :param key: The dot-separated key
        :raises ConfigKeyError: If a part of the key is missing or is not a table
        :return: The value, a nested dict for a table
        """
        cur: Any = self._data
        parts = key.split(".")
        for i, part in enumerate(parts):
            if not isinstance(cur, dict):
                raise ConfigKeyError(
                    key, f"not found: '{'.'.join(parts[:i])}' is not a table"
                )
            if part not in cur:
                where = f"under '{'.'.join(parts[:i])}'" if i else "at the top level"
                raise ConfigKeyError(key, f"not found: no '{part}' {where}")
            cur = cur[part]
        return cur

    def set(self, key: str, value: Any) -> None:
        """
        Set the value at ``key`` and write the file with ``0o600`` permissions,
        creating missing tables and the config directory.

        :param key: The dot-separated key
        :param value: The value to set
        :raises ConfigKeyError: If a parent part of the key is not a table
        """
        parts = key.split(".")
        cur = self._data
        for i, part in enumerate(parts[:-1]):
            cur = cur.setdefault(part, {})
            if not isinstance(cur, dict):
                raise ConfigKeyError(
                    key, f"cannot be set: '{'.'.join(parts[: i + 1])}' is not a table"
                )
        cur[parts[-1]] = value
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("w") as f:
            rtoml.dump(self._data, f, none_value="")
        self.path.chmod(0o600)

    def delete(self) -> None:
        """
        Delete the config file.

        :raises FileNotFoundError: If the file does not exist
        """
        self.path.unlink()
