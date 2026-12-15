# Crawlora Pinterest API client for PHP (`crawlora/pinterest`)

This PHP package calls Crawlora's hosted Pinterest API at `https://api.crawlora.net/api/v1`. It exposes 8 endpoints covering search, pins, boards, ideas, categories, and public user profiles. It does not call or scrape Pinterest directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinterest-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinterest-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinterest-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinterest-php-pricing)

## Install

```sh
composer require crawlora/pinterest
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinterest-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinterest-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Pinterest\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("pinterest-search", ['query' => 'interior design']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 8 API operations.

## Supported Pinterest API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-pinterest/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinterest-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinterest-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-pinterest). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-pinterest/blob/main/docs/usage.md).
