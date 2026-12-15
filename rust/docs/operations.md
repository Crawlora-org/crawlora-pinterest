# Crawlora Pinterest Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `8`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| pinterest | `pinterest.board` | `pinterest-board` | `GET /pinterest/board/{username}/{slug}` | `username` (path String required)<br>`slug` (path String required) | `ApiKeyAuth` | `PinterestBoardResponse` |  |
| pinterest | `pinterest.categories` | `pinterest-categories` | `GET /pinterest/categories` | none | `ApiKeyAuth` | `PinterestCategoriesResponse` |  |
| pinterest | `pinterest.idea` | `pinterest-idea` | `GET /pinterest/ideas/{id}` | `id` (path String required) | `ApiKeyAuth` | `PinterestIdeaResponse` |  |
| pinterest | `pinterest.pin` | `pinterest-pin` | `GET /pinterest/pin/{id}` | `id` (path String required) | `ApiKeyAuth` | `PinterestPinResponse` |  |
| pinterest | `pinterest.search` | `pinterest-search` | `GET /pinterest/search` | `query` (query String required) | `ApiKeyAuth` | `PinterestSearchResponse` |  |
| pinterest | `pinterest.user` | `pinterest-user` | `GET /pinterest/user/{username}` | `username` (path String required) | `ApiKeyAuth` | `PinterestUserResponse` |  |
| pinterest | `pinterest.user_boards` | `pinterest-user-boards` | `GET /pinterest/user/{username}/boards` | `username` (path String required) | `ApiKeyAuth` | `PinterestUserBoardsResponse` |  |
| pinterest | `pinterest.user_pins` | `pinterest-user-pins` | `GET /pinterest/user/{username}/pins` | `username` (path String required) | `ApiKeyAuth` | `PinterestUserPinsResponse` |  |
