# Pinterest API endpoint reference and client usage

This reference lists all 8 public Pinterest API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/pinterest`, `crawlora-pinterest`, and `crawlora-pinterest` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Pinterest locally; Crawlora is independent from and not endorsed by Pinterest or its owners.

The package tracks the public API contract revision `sha256:baf8ab2dbc69173f938a34e97119dfcd48586ac6aed3306ef50a02f3fa743b24` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `pinterest`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `board` | `board` | `pinterest.board` | `GET /pinterest/board/{username}/{slug}` | `username` (path, required), `slug` (path, required) | Get a Pinterest board's detail |
| `categories` | `categories` | `pinterest.categories` | `GET /pinterest/categories` | — | Get Pinterest's "Ideas" category list |
| `idea` | `idea` | `pinterest.idea` | `GET /pinterest/ideas/{id}` | `id` (path, required) | Get a Pinterest "Ideas" category's detail feed |
| `pin` | `pin` | `pinterest.pin` | `GET /pinterest/pin/{id}` | `id` (path, required) | Get a Pinterest pin's full detail |
| `search` | `search` | `pinterest.search` | `GET /pinterest/search` | `query` (query, required) | Search Pinterest pins |
| `user` | `user` | `pinterest.user` | `GET /pinterest/user/{username}` | `username` (path, required) | Get a Pinterest user's public profile |
| `userBoards` | `user_boards` | `pinterest.user_boards` | `GET /pinterest/user/{username}/boards` | `username` (path, required) | Get a Pinterest user's boards |
| `userPins` | `user_pins` | `pinterest.user_pins` | `GET /pinterest/user/{username}/pins` | `username` (path, required) | Get a Pinterest user's own pins |

## Client forms

- JavaScript: import `PinterestClient` (also exported as `Client`) from `@crawlora-org/pinterest`; use `new PinterestClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `PinterestClient` (also exported as `Client`) from `crawlora_pinterest`; use `with PinterestClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncPinterestClient`, used with `async with` and `await`.
- Rust: add `crawlora-pinterest` with Cargo; import `Client` and the generated operation parameter struct, then call `client.pinterest.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-pinterest/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
