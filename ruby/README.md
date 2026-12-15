# Crawlora Pinterest API client for Ruby (`crawlora-pinterest`)

This Ruby gem calls Crawlora's hosted Pinterest API at `https://api.crawlora.net/api/v1`. It exposes 8 endpoints covering search, pins, boards, ideas, categories, and public user profiles; it does not call or scrape Pinterest directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinterest-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinterest-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinterest-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinterest-ruby-pricing)

## Install

```ruby
gem "crawlora-pinterest"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinterest-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinterest-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/pinterest"

client = Crawlora::Pinterest::Client.new
result = client.request("pinterest-search", JSON.parse("{\"query\": \"interior design\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 8 API operations.

```ruby
client = Crawlora::Pinterest::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Pinterest API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-pinterest/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinterest-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinterest-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-pinterest) for account setup, the API operation reference, and release history.
