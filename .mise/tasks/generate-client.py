#!/usr/bin/env -S uv run --script
# fmt: off
#MISE description="Generate Immich API client"
# fmt: on
# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "jdk4py==25.0.5.1",
# ]
# ///

from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess  # nosec: B404
import tempfile
import urllib.request
from pathlib import Path

from jdk4py import JAVA


def project_root() -> Path:
    # This file lives at .mise/tasks/generate-client.py
    return Path(__file__).resolve().parents[2]


# openapi-generator release plus our open upstream PRs, built from
# https://github.com/timonrieger/openapi-generator/tree/immichpy/immichpy
GENERATOR_RELEASE = "immichpy-v7.29.0-1"
GENERATOR_SHA256 = "48d45b8f24a9e9a57e796f891f60becea866208822b2c1d024e487da4dda99c4"


def generator_jar() -> Path:
    if local_jar := os.environ.get("OPENAPI_GENERATOR_JAR"):
        return Path(local_jar)
    jar = (
        Path.home()
        / ".cache"
        / "immichpy"
        / f"openapi-generator-{GENERATOR_RELEASE}.jar"
    )
    if not jar.exists():
        url = (
            "https://github.com/timonrieger/openapi-generator/releases/download/"
            f"{GENERATOR_RELEASE}/openapi-generator-cli.jar"
        )
        print(f"Downloading openapi-generator from: {url}")
        with urllib.request.urlopen(url) as response:  # nosec: B310
            data = response.read()
        jar.parent.mkdir(parents=True, exist_ok=True)
        jar.write_bytes(data)
    assert hashlib.sha256(jar.read_bytes()).hexdigest() == GENERATOR_SHA256  # nosec: B101
    return jar


def openapi_url(ref: str) -> str:
    return (
        "https://raw.githubusercontent.com/immich-app/immich/"
        f"{ref}/open-api/immich-openapi-specs.json"
    )


# The uuid/date patterns only repeat the field's type (stricter: v4-only UUIDs), and
# `re` cannot compile unicode property escapes (`\p{L}` in emails). Drop them, server validates anyways.
PATTERN_FREE_FORMATS = {"email", "uuid", "date-time", "date"}


def drop_format_patterns(schema: dict[str, object]) -> dict[str, object]:
    if (
        isinstance(schema.get("format"), str)
        and schema["format"] in PATTERN_FREE_FORMATS
    ) or (isinstance(schema.get("pattern"), str) and "\\p{" in schema["pattern"]):
        schema.pop("pattern", None)
    return schema


# Newer Immich servers add enum values in non-breaking releases; keep them as
# pseudo-members instead of failing to parse the whole response.
ENUM_MISSING_METHOD = """

    @classmethod
    def _missing_(cls, value: object) -> Self | None:
        if not isinstance(value, cls._member_type_):
            return None
        member = cls._member_type_.__new__(cls, value)
        member._name_ = str(value)
        member._value_ = value
        return member
"""

# anyOf/oneOf wrappers only (de)serialize `actual_instance` in `from_json`/`to_dict`; plain
# `model_validate` drops raw values and `model_dump` returns the wrapper's own fields.
WRAPPER_RAW_METHODS = """    @model_validator(mode="before")
    @classmethod
    def _from_raw(cls, data: Any) -> Any:
        if isinstance(data, dict) and "actual_instance" not in data:
            return {"actual_instance": cls.from_dict(data).actual_instance}
        return data

    @model_serializer
    def _to_raw(self) -> Any:
        return self.actual_instance

    def __init__(self, *args, **kwargs) -> None:"""


def rewrite_imports_in_tree(root: Path) -> int:
    """
    Rewrite OpenAPI generator absolute imports:
      from generated...  -> from immichpy.client.generated...
      import generated... -> import immichpy.client.generated...

    Also make enums accept unknown values, let anyOf/oneOf wrappers validate
    and dump raw values, and send integer headers as strings.
    """
    replacements: list[tuple[str, str]] = [
        ("from generated.", "from immichpy.client.generated."),
        ("from generated ", "from immichpy.client.generated "),
        ("import generated.", "import immichpy.client.generated."),
        ("import generated", "import immichpy.client.generated"),
        ("klass = getattr(generated", "klass = getattr(immichpy.client.generated"),
        (
            "return cls(json.loads(json_str))\n",
            "return cls(json.loads(json_str))\n" + ENUM_MISSING_METHOD,
        ),
        ("    def __init__(self, *args, **kwargs) -> None:", WRAPPER_RAW_METHODS),
        # aiohttp only sends string header values; booleans are lowered later on
        (
            "        headers[name] = value\n",
            "        headers[name] = str(value) if type(value) is int else value\n",
        ),
        *(
            (line, line + "from pydantic import model_serializer, model_validator\n")
            for line in (
                "from typing import Union, Any, List, Set, TYPE_CHECKING, Optional, Dict, Literal, Self\n",
                "from typing import Union, List, Set, Optional, Dict, Literal, Self\n",
            )
        ),
    ]

    changed = 0
    for path in root.rglob("*.py"):
        text = path.read_text(encoding="utf-8")
        new_text = text
        for old, new in replacements:
            new_text = new_text.replace(old, new)
        if new_text != text:
            path.write_text(new_text, encoding="utf-8")
            changed += 1
    return changed


def main() -> int:
    root = project_root()
    out_dir = root / "immichpy" / "client"
    client_dir = out_dir / "generated"

    url = openapi_url(os.environ.get("IMMICH_OPENAPI_REF", "main"))
    print(f"Fetching OpenAPI spec from: {url}")
    with urllib.request.urlopen(url) as response:  # nosec: B310
        spec = json.load(response, object_hook=drop_format_patterns)
    spec_file = Path(tempfile.mkdtemp()) / "immich-openapi-specs.json"
    spec_file.write_text(json.dumps(spec), encoding="utf-8")

    if client_dir.exists():
        print("Deleting existing generated client folder:", client_dir)
        shutil.rmtree(client_dir)

    generator_cmd = [
        str(JAVA),
        "-jar",
        str(generator_jar()),
        "generate",
        "-i",
        str(spec_file),
        "-g",
        "python",
        "--package-name",
        "generated",
        "--global-property",
        "supportingFiles,models,apis",
        "--additional-properties",
        "pipPackageName=immichpy,lazyImports=true",
        "-o",
        str(out_dir),
        "--openapi-generator-ignore-list",
        "setup.py,setup.cfg,pyproject.toml,tox.ini,py.typed,.gitignore,.gitlab-ci.yml,.github/,git_push.sh,test/,docs/,.travis.yml,test-requirements.txt,requirements.txt,README.md,.openapi-generator-ignore",
        "--minimal-update",
        "--library",
        "asyncio",
    ]
    if template_dir := os.environ.get("OPENAPI_GENERATOR_TEMPLATE_DIR"):
        generator_cmd += ["-t", template_dir]
    subprocess.run(generator_cmd, cwd=str(root), check=True)  # nosec: B603

    if not client_dir.exists():
        print(f"Expected generated directory not found: {client_dir}")
        return 1

    changed = rewrite_imports_in_tree(client_dir)
    print(f"Rewrote imports in {changed} files under {client_dir}")

    print("Done.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
