---
description: Install the async immichpy client with pip or uv and make your first typed call to the Immich API.
---

# Client Getting Started

!!! info "Why immichpy?"
    Looking for a stable, ecosystem-aligned API client? Read the [adoption rationale](../overview/why.md).

## Installation

You need Python 3.11–3.15 installed to be able to use this library.

=== "uv"

    ``` bash
    uv add immichpy
    ```

=== "pip"

    ``` bash
    pip install immichpy
    ```

## Structure

This client is **async-only** (see [synchronous usage](integration-guide.md#synchronous-clients)). It exposes API groups as attributes, and endpoints as methods on those groups. Groups and endpoints are documented in the [Reference](reference/index.md) section. See the [Immich API documentation](https://api.immich.app/endpoints) for more information.

## Setup

1. Have your Immich server running or use the [demo server](https://demo.immich.app).
2. Get an API key from your [Immich account settings](https://my.immich.app/user-settings?isOpen=api-keys).

## Basic Usage

You can use the client with or without a context manager.

=== "With a context manager (recommended)"

    ``` python title="main.py"
    import asyncio
    from immichpy import AsyncClient


    async def main():
        async with AsyncClient(
            api_key="your-immich-api-key", base_url="http://localhost:2283/api"
        ) as client:
            print(await client.server.get_about_info())


    asyncio.run(main())
    ```

=== "Without a context manager"

    ``` python title="main.py"
    import asyncio
    from immichpy import AsyncClient


    async def main():
        client = AsyncClient(
            api_key="your-immich-api-key", base_url="http://localhost:2283/api"
        )
        try:
            print(await client.server.get_about_info())
        finally:
            await client.close()


    asyncio.run(main())
    ```

Run it with

<!-- termynal -->

```console
$ python main.py

ServerAboutResponseDto(build='20375083601', build_image='main', ..., version='v2.4.1', version_url='https://github.com/immich-app/immich/releases/tag/v2.4.1')
```
