from pathlib import Path

from hishel.httpx2 import CacheClient
from hishel import SqliteStorage
from pypokeclient import Client


def test_cache_hit():
    cached_client = CacheClient(
        storage=SqliteStorage(database_path=".cache/hishel/pypokeclient_pytest.db"),
        base_url="https://pokeapi.co/api/v2/",
    )
    with Client(cached_client) as client:
        response = client._api_request("https://pokeapi.co/api/v2/pokemon/fuecoco")
        cached_response = client._api_request("https://pokeapi.co/api/v2/pokemon/fuecoco")
        assert not response.extensions.get("caching", {}).get("from_cache", False)
        assert cached_response.extensions.get("caching", {}).get("from_cache",  False)

    cached_client.storage.close()
    Path(".cache/hishel/pypokeclient_pytest.db").unlink(missing_ok=True)


def test_client_is_not_cached():
    with Client() as client:
        first_response = client._api_request("https://pokeapi.co/api/v2/pokemon/skeledirge")
        second_response = client._api_request("https://pokeapi.co/api/v2/pokemon/skeledirge")
        assert not first_response.extensions.get("hishel_from_cache", False)
        assert not second_response.extensions.get("hishel_from_cache", False)
