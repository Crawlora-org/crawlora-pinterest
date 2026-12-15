"""Typed Pinterest client for the Crawlora hosted API."""

from .platform import PinterestClient, AsyncPinterestClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = PinterestClient
AsyncClient = AsyncPinterestClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Pinterest'
PLATFORM = 'pinterest'
CONTRACT_REVISION = 'sha256:baf8ab2dbc69173f938a34e97119dfcd48586ac6aed3306ef50a02f3fa743b24'

__all__ = [
    "PinterestClient", "AsyncPinterestClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
