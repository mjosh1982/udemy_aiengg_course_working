from fastmcp import FastMCP

mcp = FastMCP("Weather Server")


@mcp.tool()
def get_weather(city: str):
    """
    Get the weather information for a given city.

    Args:
        city (str): The name of the city to get the weather for.
    Returns:
        str: A string containing the weather information for the specified city.
    """
    # For demonstration purposes, we'll return a mock weather response.
    # In a real implementation, you would fetch data from a weather API.
    mock_weather_data = {
        "New York": "Sunny, 25°C",
        "Los Angeles": "Cloudy, 22°C",
        "Chicago": "Rainy, 18°C",
        "Houston": "Thunderstorms, 30°C",
        "Phoenix": "Hot, 35°C",
        "Mumbai": "Humid, 28°C",
        "Pune": "Partly Cloudy, 27°C",
        "Delhi": "Sunny, 32°C",
        "London": "Cloudy, 15°C"
    }

    return mock_weather_data.get(city, "Weather data not available for this city.")


if __name__ == "__main__":
    print("....Starting Weather MCP Server....")
    mcp.run()
