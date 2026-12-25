"""
Tests for the Weather MCP server over HTTP.

server.py runs on http://127.0.0.1:8000/mcp. The `http_server` fixture starts it
once per test session (or reuses it if it's already running) and stops it after.

Run from this folder:
    ../../.venv/bin/python -m pytest test_server.py -v
"""

import json
import socket
import subprocess
import sys
import time
from pathlib import Path

import pytest
import pytest_asyncio
from fastmcp import Client

pytestmark = pytest.mark.asyncio

HOST, PORT = "127.0.0.1", 8000
SERVER_URL = f"http://{HOST}:{PORT}/mcp"
SERVER_SCRIPT = Path(__file__).resolve().parent / "server.py"

EXPECTED_CITIES = [
    "Delhi", "Paris", "Sydney", "London", "New York", "Los Angeles",
    "Chicago", "Houston", "Phoenix", "Mumbai", "Pune",
]


def _port_open() -> bool:
    with socket.socket() as s:
        s.settimeout(0.5)
        return s.connect_ex((HOST, PORT)) == 0


@pytest.fixture(scope="session")
def http_server():
    if _port_open():
        # Server already running (e.g. started from PyCharm) - reuse it.
        yield SERVER_URL
        return

    proc = subprocess.Popen(
        [sys.executable, str(SERVER_SCRIPT)],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        deadline = time.time() + 15
        while not _port_open():
            if proc.poll() is not None:
                pytest.fail(f"server.py exited early with code {proc.returncode}")
            if time.time() > deadline:
                pytest.fail(f"server.py did not start on {SERVER_URL} within 15s")
            time.sleep(0.2)
        yield SERVER_URL
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=5)
        except subprocess.TimeoutExpired:
            proc.kill()


@pytest_asyncio.fixture
async def client(http_server):
    async with Client(http_server) as c:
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


# ---------- weather_report (prompt) ----------

async def test_weather_report_prompt_is_registered(client):
    prompts = await client.list_prompts()
    assert [p.name for p in prompts] == ["weather_report"]
    assert [a.name for a in prompts[0].arguments] == ["city"]


async def test_weather_report_prompt_includes_city(client):
    result = await client.get_prompt("weather_report", {"city": "Delhi"})
    text = result.messages[0].content.text
    assert result.messages[0].role == "user"
    assert "for Delhi" in text
    for item in ("Current weather", "Temperature", "A short recommendation"):
        assert item in text


async def test_weather_report_prompt_requires_city(client):
    with pytest.raises(Exception):
        await client.get_prompt("weather_report", {})
