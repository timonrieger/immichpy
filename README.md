<h1 align="center">immichpy</h1>
<h3 align="center">Typed Python client and CLI for the <a href="https://immich.app">Immich</a> API.</h3>
<p align="center">
    <a href="https://pypi.org/project/immichpy" target="_blank">
        <img src="https://img.shields.io/pypi/v/immichpy?color=blue&label=pypi%20package" alt="Package version">
    </a>
    <a href="https://pypi.org/project/immichpy" target="_blank">
        <img src="https://img.shields.io/pypi/dm/immichpy?color=blue" alt="Downloads">
    </a>
    <a href="https://pypi.org/project/immichpy" target="_blank">
        <img src="https://img.shields.io/pypi/pyversions/immichpy.svg?color=blue" alt="Supported Python versions">
    </a>
    <a href="https://github.com/timonrieger/immichpy/blob/main/COMPATIBILITY.csv" target="_blank">
        <img src="https://img.shields.io/badge/dynamic/regex?url=https://raw.githubusercontent.com/timonrieger/immichpy/main/COMPATIBILITY.csv&search=,(v%5B%5E,%5D%2B),%5B%5E,%5Cn%5D*%5Cs*%24&replace=%E2%89%A5%20%241&label=supported%20Immich%20versions&color=blue" alt="Supported Immich version">
    </a>
    <img src="https://img.shields.io/github/actions/workflow/status/timonrieger/immichpy/cd.yml?branch=main&event=push&logo=github&label=Continuous%20Delivery&color=blue" alt="CD Status">
</p>

> [!NOTE]
> This project is not affiliated with or endorsed by Immich.

An async client with Pydantic models and a CLI for scripting and automation, both generated from the Immich OpenAPI spec and synced with every Immich release.

## Quickstart

### Client

```bash
pip install immichpy
```

```python
import asyncio
from immichpy import AsyncClient


async def main():
    async with AsyncClient(
        api_key="your-immich-api-key", base_url="http://localhost:2283/api"
    ) as client:
        print(await client.server.get_about_info())


asyncio.run(main())
```

### CLI

```bash
pip install "immichpy[cli]"
immichpy setup
immichpy server get-about-info
```

See the [CLI examples](https://immichpy.timonrieger.de/cli/examples/) for common tasks such as uploading folders, sharing albums and triggering library scans.

## Documentation

For full documentation, visit [immichpy.timonrieger.de](https://immichpy.timonrieger.de).

## Who uses immichpy?

See [who uses immichpy](https://immichpy.timonrieger.de/overview/who-uses-immichpy) for a list of known projects built on it.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
