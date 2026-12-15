import os

from crawlora_pinterest import PinterestClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with PinterestClient(api_key=api_key) as client:
    search = client.search(query='interior design')
    print('search', search)
    categories = client.categories()
    print('categories', categories)
