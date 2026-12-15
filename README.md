# Pinterest clients for Crawlora

Official Crawlora client packages for the hosted Pinterest API. Access 8 API endpoints covering search, pins, boards, ideas, categories, and public user profiles from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Pinterest locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Pinterest or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinterest-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinterest-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinterest-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinterest-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/pinterest`](javascript/README.md)
- Python: [`crawlora-pinterest`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-pinterest`](go.mod)
- Ruby: [`crawlora-pinterest`](ruby/README.md)
- Java: [`net.crawlora:crawlora-pinterest:0.1.0`](java/README.md)
- PHP: [`crawlora/pinterest`](php/README.md)
- Rust: [`crawlora-pinterest`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinterest-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinterest-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinterest-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 8 selected public Pinterest API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
