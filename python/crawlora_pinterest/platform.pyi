from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelPinterestUserPinsResponseDoc = TypedDict('ModelPinterestUserPinsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPinterestUserPinsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPinterestUserPinsResponse = TypedDict('ModelPinterestUserPinsResponse', {
    'pins': NotRequired[list[ModelPinterestPinSummary]],
    'username': NotRequired[str],
}, total=False)

ModelPinterestPinSummary = TypedDict('ModelPinterestPinSummary', {
    'board_name': NotRequired[str],
    'description': NotRequired[str],
    'domain': NotRequired[str],
    'dominant_color': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'link': NotRequired[str],
    'pinner_username': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelPinterestUserBoardsResponseDoc = TypedDict('ModelPinterestUserBoardsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPinterestUserBoardsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPinterestUserBoardsResponse = TypedDict('ModelPinterestUserBoardsResponse', {
    'boards': NotRequired[list[ModelPinterestBoard]],
    'extras': NotRequired[dict[str, Any]],
    'username': NotRequired[str],
}, total=False)

ModelPinterestBoard = TypedDict('ModelPinterestBoard', {
    'cover_image_url': NotRequired[str],
    'description': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'follower_count': NotRequired[int],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'owner_username': NotRequired[str],
    'pin_count': NotRequired[int],
    'privacy': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelPinterestUserResponseDoc = TypedDict('ModelPinterestUserResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPinterestUser],
    'msg': NotRequired[str],
}, total=False)

ModelPinterestUser = TypedDict('ModelPinterestUser', {
    'about': NotRequired[str],
    'avatar_url': NotRequired[str],
    'board_count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'follower_count': NotRequired[int],
    'following_count': NotRequired[int],
    'full_name': NotRequired[str],
    'is_verified_merchant': NotRequired[bool],
    'pin_count': NotRequired[int],
    'username': NotRequired[str],
    'website_url': NotRequired[str],
}, total=False)

ModelPinterestSearchResponseDoc = TypedDict('ModelPinterestSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPinterestSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPinterestSearchResponse = TypedDict('ModelPinterestSearchResponse', {
    'extras': NotRequired[dict[str, Any]],
    'pins': NotRequired[list[ModelPinterestPinSummary]],
    'query': NotRequired[str],
}, total=False)

ModelPinterestPinResponseDoc = TypedDict('ModelPinterestPinResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPinterestPinDetail],
    'msg': NotRequired[str],
}, total=False)

ModelPinterestPinDetail = TypedDict('ModelPinterestPinDetail', {
    'board_name': NotRequired[str],
    'comment_count': NotRequired[int],
    'created_at': NotRequired[str],
    'description': NotRequired[str],
    'domain': NotRequired[str],
    'dominant_color': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'image_url': NotRequired[str],
    'link': NotRequired[str],
    'pinner_username': NotRequired[str],
    'repin_count': NotRequired[int],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelPinterestIdeaResponseDoc = TypedDict('ModelPinterestIdeaResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPinterestIdeaResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPinterestIdeaResponse = TypedDict('ModelPinterestIdeaResponse', {
    'description': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'follower_count': NotRequired[int],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'pins': NotRequired[list[ModelPinterestPinSummary]],
}, total=False)

ModelPinterestCategoriesResponseDoc = TypedDict('ModelPinterestCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPinterestCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPinterestCategoriesResponse = TypedDict('ModelPinterestCategoriesResponse', {
    'categories': NotRequired[list[ModelPinterestCategory]],
}, total=False)

ModelPinterestCategory = TypedDict('ModelPinterestCategory', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelPinterestBoardResponseDoc = TypedDict('ModelPinterestBoardResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelPinterestBoardResponse],
    'msg': NotRequired[str],
}, total=False)

ModelPinterestBoardResponse = TypedDict('ModelPinterestBoardResponse', {
    'cover_image_url': NotRequired[str],
    'description': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'follower_count': NotRequired[int],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'owner_username': NotRequired[str],
    'pin_count': NotRequired[int],
    'pins': NotRequired[list[ModelPinterestPinSummary]],
    'pins_extras': NotRequired[dict[str, Any]],
    'privacy': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

PinterestBoardResponse = ModelPinterestBoardResponseDoc
PinterestBoardParams = TypedDict('PinterestBoardParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
    'slug': Required[str],
}, total=False)

PinterestCategoriesResponse = ModelPinterestCategoriesResponseDoc
PinterestCategoriesParams = TypedDict('PinterestCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

PinterestIdeaResponse = ModelPinterestIdeaResponseDoc
PinterestIdeaParams = TypedDict('PinterestIdeaParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

PinterestPinResponse = ModelPinterestPinResponseDoc
PinterestPinParams = TypedDict('PinterestPinParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

PinterestSearchResponse = ModelPinterestSearchResponseDoc
PinterestSearchParams = TypedDict('PinterestSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
}, total=False)

PinterestUserResponse = ModelPinterestUserResponseDoc
PinterestUserParams = TypedDict('PinterestUserParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
}, total=False)

PinterestUserBoardsResponse = ModelPinterestUserBoardsResponseDoc
PinterestUserBoardsParams = TypedDict('PinterestUserBoardsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
}, total=False)

PinterestUserPinsResponse = ModelPinterestUserPinsResponseDoc
PinterestUserPinsParams = TypedDict('PinterestUserPinsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'username': Required[str],
}, total=False)

class PinterestGroup:
    @overload
    def board(self, **params: Unpack[PinterestBoardStreamParams]) -> BinaryIO: ...
    @overload
    def board(self, **params: Unpack[PinterestBoardTextResponseParams]) -> str: ...
    @overload
    def board(self, **params: Unpack[PinterestBoardDefaultParams]) -> PinterestBoardResponse: ...
    @overload
    def categories(self, **params: Unpack[PinterestCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[PinterestCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[PinterestCategoriesDefaultParams]) -> PinterestCategoriesResponse: ...
    @overload
    def idea(self, **params: Unpack[PinterestIdeaStreamParams]) -> BinaryIO: ...
    @overload
    def idea(self, **params: Unpack[PinterestIdeaTextResponseParams]) -> str: ...
    @overload
    def idea(self, **params: Unpack[PinterestIdeaDefaultParams]) -> PinterestIdeaResponse: ...
    @overload
    def pin(self, **params: Unpack[PinterestPinStreamParams]) -> BinaryIO: ...
    @overload
    def pin(self, **params: Unpack[PinterestPinTextResponseParams]) -> str: ...
    @overload
    def pin(self, **params: Unpack[PinterestPinDefaultParams]) -> PinterestPinResponse: ...
    @overload
    def search(self, **params: Unpack[PinterestSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[PinterestSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[PinterestSearchDefaultParams]) -> PinterestSearchResponse: ...
    @overload
    def user(self, **params: Unpack[PinterestUserStreamParams]) -> BinaryIO: ...
    @overload
    def user(self, **params: Unpack[PinterestUserTextResponseParams]) -> str: ...
    @overload
    def user(self, **params: Unpack[PinterestUserDefaultParams]) -> PinterestUserResponse: ...
    @overload
    def user_boards(self, **params: Unpack[PinterestUserBoardsStreamParams]) -> BinaryIO: ...
    @overload
    def user_boards(self, **params: Unpack[PinterestUserBoardsTextResponseParams]) -> str: ...
    @overload
    def user_boards(self, **params: Unpack[PinterestUserBoardsDefaultParams]) -> PinterestUserBoardsResponse: ...
    @overload
    def user_pins(self, **params: Unpack[PinterestUserPinsStreamParams]) -> BinaryIO: ...
    @overload
    def user_pins(self, **params: Unpack[PinterestUserPinsTextResponseParams]) -> str: ...
    @overload
    def user_pins(self, **params: Unpack[PinterestUserPinsDefaultParams]) -> PinterestUserPinsResponse: ...

OperationId = Literal[
    'pinterest-board',
    'pinterest-categories',
    'pinterest-idea',
    'pinterest-pin',
    'pinterest-search',
    'pinterest-user',
    'pinterest-user-boards',
    'pinterest-user-pins',
]

class CrawloraClient:
    pinterest: PinterestGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pinterest-board'],
        params: PinterestBoardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PinterestBoardResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pinterest-categories'],
        params: PinterestCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PinterestCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pinterest-idea'],
        params: PinterestIdeaParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PinterestIdeaResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pinterest-pin'],
        params: PinterestPinParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PinterestPinResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pinterest-search'],
        params: PinterestSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PinterestSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pinterest-user'],
        params: PinterestUserParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PinterestUserResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pinterest-user-boards'],
        params: PinterestUserBoardsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PinterestUserBoardsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['pinterest-user-pins'],
        params: PinterestUserPinsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PinterestUserPinsResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['pinterest-board'],
        params: PinterestBoardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PinterestBoardResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pinterest-categories'],
        params: PinterestCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PinterestCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pinterest-idea'],
        params: PinterestIdeaParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PinterestIdeaResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pinterest-pin'],
        params: PinterestPinParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PinterestPinResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pinterest-search'],
        params: PinterestSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PinterestSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pinterest-user'],
        params: PinterestUserParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PinterestUserResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pinterest-user-boards'],
        params: PinterestUserBoardsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PinterestUserBoardsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['pinterest-user-pins'],
        params: PinterestUserPinsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> PinterestUserPinsResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class PinterestClient(CrawloraClient):
    def __enter__(self) -> PinterestClient: ...
    @overload
    def board(self, **params: Unpack[PinterestBoardStreamParams]) -> BinaryIO: ...
    @overload
    def board(self, **params: Unpack[PinterestBoardTextResponseParams]) -> str: ...
    @overload
    def board(self, **params: Unpack[PinterestBoardDefaultParams]) -> PinterestBoardResponse: ...
    @overload
    def categories(self, **params: Unpack[PinterestCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[PinterestCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[PinterestCategoriesDefaultParams]) -> PinterestCategoriesResponse: ...
    @overload
    def idea(self, **params: Unpack[PinterestIdeaStreamParams]) -> BinaryIO: ...
    @overload
    def idea(self, **params: Unpack[PinterestIdeaTextResponseParams]) -> str: ...
    @overload
    def idea(self, **params: Unpack[PinterestIdeaDefaultParams]) -> PinterestIdeaResponse: ...
    @overload
    def pin(self, **params: Unpack[PinterestPinStreamParams]) -> BinaryIO: ...
    @overload
    def pin(self, **params: Unpack[PinterestPinTextResponseParams]) -> str: ...
    @overload
    def pin(self, **params: Unpack[PinterestPinDefaultParams]) -> PinterestPinResponse: ...
    @overload
    def search(self, **params: Unpack[PinterestSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[PinterestSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[PinterestSearchDefaultParams]) -> PinterestSearchResponse: ...
    @overload
    def user(self, **params: Unpack[PinterestUserStreamParams]) -> BinaryIO: ...
    @overload
    def user(self, **params: Unpack[PinterestUserTextResponseParams]) -> str: ...
    @overload
    def user(self, **params: Unpack[PinterestUserDefaultParams]) -> PinterestUserResponse: ...
    @overload
    def user_boards(self, **params: Unpack[PinterestUserBoardsStreamParams]) -> BinaryIO: ...
    @overload
    def user_boards(self, **params: Unpack[PinterestUserBoardsTextResponseParams]) -> str: ...
    @overload
    def user_boards(self, **params: Unpack[PinterestUserBoardsDefaultParams]) -> PinterestUserBoardsResponse: ...
    @overload
    def user_pins(self, **params: Unpack[PinterestUserPinsStreamParams]) -> BinaryIO: ...
    @overload
    def user_pins(self, **params: Unpack[PinterestUserPinsTextResponseParams]) -> str: ...
    @overload
    def user_pins(self, **params: Unpack[PinterestUserPinsDefaultParams]) -> PinterestUserPinsResponse: ...

class AsyncPinterestClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncPinterestClient: ...
    pinterest: _AsyncPinterestGroup
    @overload
    async def board(self, **params: Unpack[PinterestBoardStreamParams]) -> BinaryIO: ...
    @overload
    async def board(self, **params: Unpack[PinterestBoardTextResponseParams]) -> str: ...
    @overload
    async def board(self, **params: Unpack[PinterestBoardDefaultParams]) -> PinterestBoardResponse: ...
    @overload
    async def categories(self, **params: Unpack[PinterestCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[PinterestCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[PinterestCategoriesDefaultParams]) -> PinterestCategoriesResponse: ...
    @overload
    async def idea(self, **params: Unpack[PinterestIdeaStreamParams]) -> BinaryIO: ...
    @overload
    async def idea(self, **params: Unpack[PinterestIdeaTextResponseParams]) -> str: ...
    @overload
    async def idea(self, **params: Unpack[PinterestIdeaDefaultParams]) -> PinterestIdeaResponse: ...
    @overload
    async def pin(self, **params: Unpack[PinterestPinStreamParams]) -> BinaryIO: ...
    @overload
    async def pin(self, **params: Unpack[PinterestPinTextResponseParams]) -> str: ...
    @overload
    async def pin(self, **params: Unpack[PinterestPinDefaultParams]) -> PinterestPinResponse: ...
    @overload
    async def search(self, **params: Unpack[PinterestSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[PinterestSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[PinterestSearchDefaultParams]) -> PinterestSearchResponse: ...
    @overload
    async def user(self, **params: Unpack[PinterestUserStreamParams]) -> BinaryIO: ...
    @overload
    async def user(self, **params: Unpack[PinterestUserTextResponseParams]) -> str: ...
    @overload
    async def user(self, **params: Unpack[PinterestUserDefaultParams]) -> PinterestUserResponse: ...
    @overload
    async def user_boards(self, **params: Unpack[PinterestUserBoardsStreamParams]) -> BinaryIO: ...
    @overload
    async def user_boards(self, **params: Unpack[PinterestUserBoardsTextResponseParams]) -> str: ...
    @overload
    async def user_boards(self, **params: Unpack[PinterestUserBoardsDefaultParams]) -> PinterestUserBoardsResponse: ...
    @overload
    async def user_pins(self, **params: Unpack[PinterestUserPinsStreamParams]) -> BinaryIO: ...
    @overload
    async def user_pins(self, **params: Unpack[PinterestUserPinsTextResponseParams]) -> str: ...
    @overload
    async def user_pins(self, **params: Unpack[PinterestUserPinsDefaultParams]) -> PinterestUserPinsResponse: ...

class _AsyncPinterestGroup:
    @overload
    async def board(self, **params: Unpack[PinterestBoardStreamParams]) -> BinaryIO: ...
    @overload
    async def board(self, **params: Unpack[PinterestBoardTextResponseParams]) -> str: ...
    @overload
    async def board(self, **params: Unpack[PinterestBoardDefaultParams]) -> PinterestBoardResponse: ...
    @overload
    async def categories(self, **params: Unpack[PinterestCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[PinterestCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[PinterestCategoriesDefaultParams]) -> PinterestCategoriesResponse: ...
    @overload
    async def idea(self, **params: Unpack[PinterestIdeaStreamParams]) -> BinaryIO: ...
    @overload
    async def idea(self, **params: Unpack[PinterestIdeaTextResponseParams]) -> str: ...
    @overload
    async def idea(self, **params: Unpack[PinterestIdeaDefaultParams]) -> PinterestIdeaResponse: ...
    @overload
    async def pin(self, **params: Unpack[PinterestPinStreamParams]) -> BinaryIO: ...
    @overload
    async def pin(self, **params: Unpack[PinterestPinTextResponseParams]) -> str: ...
    @overload
    async def pin(self, **params: Unpack[PinterestPinDefaultParams]) -> PinterestPinResponse: ...
    @overload
    async def search(self, **params: Unpack[PinterestSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[PinterestSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[PinterestSearchDefaultParams]) -> PinterestSearchResponse: ...
    @overload
    async def user(self, **params: Unpack[PinterestUserStreamParams]) -> BinaryIO: ...
    @overload
    async def user(self, **params: Unpack[PinterestUserTextResponseParams]) -> str: ...
    @overload
    async def user(self, **params: Unpack[PinterestUserDefaultParams]) -> PinterestUserResponse: ...
    @overload
    async def user_boards(self, **params: Unpack[PinterestUserBoardsStreamParams]) -> BinaryIO: ...
    @overload
    async def user_boards(self, **params: Unpack[PinterestUserBoardsTextResponseParams]) -> str: ...
    @overload
    async def user_boards(self, **params: Unpack[PinterestUserBoardsDefaultParams]) -> PinterestUserBoardsResponse: ...
    @overload
    async def user_pins(self, **params: Unpack[PinterestUserPinsStreamParams]) -> BinaryIO: ...
    @overload
    async def user_pins(self, **params: Unpack[PinterestUserPinsTextResponseParams]) -> str: ...
    @overload
    async def user_pins(self, **params: Unpack[PinterestUserPinsDefaultParams]) -> PinterestUserPinsResponse: ...

PinterestBoardDefaultParams = TypedDict('PinterestBoardDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
    'slug': Required[str],
}, total=False)

PinterestBoardTextResponseParams = TypedDict('PinterestBoardTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
    'slug': Required[str],
}, total=False)

PinterestBoardStreamParams = TypedDict('PinterestBoardStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
    'slug': Required[str],
}, total=False)

PinterestCategoriesDefaultParams = TypedDict('PinterestCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

PinterestCategoriesTextResponseParams = TypedDict('PinterestCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

PinterestCategoriesStreamParams = TypedDict('PinterestCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

PinterestIdeaDefaultParams = TypedDict('PinterestIdeaDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

PinterestIdeaTextResponseParams = TypedDict('PinterestIdeaTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

PinterestIdeaStreamParams = TypedDict('PinterestIdeaStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

PinterestPinDefaultParams = TypedDict('PinterestPinDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

PinterestPinTextResponseParams = TypedDict('PinterestPinTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

PinterestPinStreamParams = TypedDict('PinterestPinStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

PinterestSearchDefaultParams = TypedDict('PinterestSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
}, total=False)

PinterestSearchTextResponseParams = TypedDict('PinterestSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
}, total=False)

PinterestSearchStreamParams = TypedDict('PinterestSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
}, total=False)

PinterestUserDefaultParams = TypedDict('PinterestUserDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
}, total=False)

PinterestUserTextResponseParams = TypedDict('PinterestUserTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
}, total=False)

PinterestUserStreamParams = TypedDict('PinterestUserStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
}, total=False)

PinterestUserBoardsDefaultParams = TypedDict('PinterestUserBoardsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
}, total=False)

PinterestUserBoardsTextResponseParams = TypedDict('PinterestUserBoardsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
}, total=False)

PinterestUserBoardsStreamParams = TypedDict('PinterestUserBoardsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
}, total=False)

PinterestUserPinsDefaultParams = TypedDict('PinterestUserPinsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'username': Required[str],
}, total=False)

PinterestUserPinsTextResponseParams = TypedDict('PinterestUserPinsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'username': Required[str],
}, total=False)

PinterestUserPinsStreamParams = TypedDict('PinterestUserPinsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'username': Required[str],
}, total=False)
