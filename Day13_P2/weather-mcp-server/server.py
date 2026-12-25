from fastmcp import FastMCP

mcp = FastMCP("Weather Server")

WEATHER_DATA = {
    "Delhi": "Sunny, 32°C",
    "Paris": "Cloudy, 9°C",
    "Sydney": "Rainy, 29°C",
    "London": "Partly cloudy, 15°C",
    "New York": "Sunny, 25°C",
    "Los Angeles": "Cloudy, 22°C",
    "Chicago": "Rainy, 18°C",
    "Houston": "Thunderstorms, 30°C",
    "Phoenix": "Hot, 35°C",
    "Mumbai": "Humid, 28°C",
    "Pune": "Partly Cloudy, 27°C"
}


@mcp.tool()
def get_weather(city: str):
    """
    Return weather information for a city.
    """

    return WEATHER_DATA.get(
        city,
        "Weather data not available."
    )


@mcp.resource("weather://cities")
def available_cities():
    """
    Return a list of available cities for which weather data is provided.
    """
    return list(WEATHER_DATA.keys())


@mcp.prompt()
def weather_report(city: str):
    return f"""
    Create a concise weather report
    for {city}.
    Include:
    1. Current weather
    2. Temperature
    3. A short recommendation
    """


if __name__ == "__main__":
    print(
        "Starting Weather MCP Server..."
    )

    mcp.run(
        transport="http",
        host="127.0.0.1",
        port=8000
    )
