# Crawlora Pinterest API client for Java

The official Java client for Crawlora's hosted Pinterest API. It exposes 8 endpoints covering search, pins, boards, ideas, categories, and public user profiles. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinterest-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinterest-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinterest-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinterest-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-pinterest</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinterest-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinterest-java-console) to get an API key.

```java
import net.crawlora.pinterest.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.search(Map.ofEntries(Map.entry("query", "interior design")));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Pinterest API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-pinterest/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinterest-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-pinterest)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=pinterest-java-api-docs)
