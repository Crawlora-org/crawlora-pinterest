# crawlora-pinterest — Pinterest API client for Python

Python client for Crawlora's hosted Pinterest API. It exposes 8 API endpoints covering search, pins, boards, ideas, categories, and public user profiles. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinterest-python-homepage); the package does not run a browser or scrape
Pinterest locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Pinterest or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinterest-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinterest-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinterest-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinterest-python-pricing)

## Install

```sh
python -m pip install crawlora-pinterest
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinterest-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinterest-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_pinterest import PinterestClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with PinterestClient(api_key=api_key) as client:
    result_1 = client.search(query='interior design')
    print(result_1)
    result_2 = client.categories()
    print(result_2)
```

The package also exports `Client` as an alias for `PinterestClient`. Operation
methods are available directly in snake_case and through the `pinterest`
group. The async package client is `AsyncPinterestClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-pinterest/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-pinterest/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_pinterest import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.search(query='interior design')
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-pinterest/blob/main/examples/python.py) for a complete usage example.

## Supported Pinterest API endpoints

This package exposes every route below through direct snake_case methods and the `pinterest` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-pinterest/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/pinterest/board/{username}/{slug}` | `pinterest-board` | Get a Pinterest board's detail |
| `GET` | `/pinterest/categories` | `pinterest-categories` | Get Pinterest's "Ideas" category list |
| `GET` | `/pinterest/ideas/{id}` | `pinterest-idea` | Get a Pinterest "Ideas" category's detail feed |
| `GET` | `/pinterest/pin/{id}` | `pinterest-pin` | Get a Pinterest pin's full detail |
| `GET` | `/pinterest/search` | `pinterest-search` | Search Pinterest pins |
| `GET` | `/pinterest/user/{username}` | `pinterest-user` | Get a Pinterest user's public profile |
| `GET` | `/pinterest/user/{username}/boards` | `pinterest-user-boards` | Get a Pinterest user's boards |
| `GET` | `/pinterest/user/{username}/pins` | `pinterest-user-pins` | Get a Pinterest user's own pins |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
