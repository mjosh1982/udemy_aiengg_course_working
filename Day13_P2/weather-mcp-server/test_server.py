"""
Tests for the Weather MCP server.

Uses FastMCP's in-memory transport (Client(mcp)), so no subprocess is spawned.

Run from this folder:
    ../../.venv/bin/python -m pytest test_server.py -v
"""

import json

import pytest
import pytest_asyncio
from fastmcp import Client

from server import mcp

pytestmark = pytest.mark.asyncio

EXPECTED_CITIES = [
    "Delhi", "Paris", "Sydney", "London", "New York", "Los Angeles",
    "Chicago", "Houston", "Phoenix", "Mumbai", "Pune",
]


@pytest_asyncio.fixture
async def client():
    async with Client(mcp) as c:
        yield c


# ---------- get_weather (tool) ----------

async def test_get_weather_is_registered(client):
    tools = await client.list_tools()
    assert [t.name for t in tools] == ["get_weather"]


@pytest.mark.parametrize(
    "city, expected",
    [
        ("Delhi", "Sunny, 32°C"),
        ("Paris", "Cloudy, 9°C"),
        ("New York", "Sunny, 25°C"),
        ("Pune", "Partly Cloudy, 27°C"),
    ],
)
async def test_get_weather_known_city(client, city, expected):
    result = await client.call_tool("get_weather", {"city": city})
    assert result.is_error is False
    assert result.content[0].text == expected


async def test_get_weather_unknown_city(client):
    result = await client.call_tool("get_weather", {"city": "Atlantis"})
    assert result.content[0].text == "Weather data not available."


async def test_get_weather_is_case_sensitive(client):
    result = await client.call_tool("get_weather", {"city": "delhi"})
    assert result.content[0].text == "Weather data not available."


async def test_get_weather_requires_city(client):
    with pytest.raises(Exception):
        await client.call_tool("get_weather", {})


# ---------- weather://cities (resource) ----------

async def test_cities_resource_is_registered(client):
    resources = await client.list_resources()
    assert [str(r.uri) for r in resources] == ["weather://cities"]


async def test_cities_resource_lists_all_cities(client):
    contents = await client.read_resource("weather://cities")
    cities = json.loads(contents[0].text)
    assert cities == EXPECTED_CITIES


async def test_every_listed_city_has_weather(client):
    contents = await client.read_resource("weather://cities")
    for city in json.loads(contents[0].text):
        result = await client.call_tool("get_weather", {"city": city})
        assert result.content[0].text != "Weather data not available."
