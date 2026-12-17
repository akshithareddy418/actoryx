from mcp.server.fastmcp import FastMCP

from tools import (
    get_total_energy,
    get_total_solar,
    get_highest_consumption_building,
    estimate_electricity_bill
)

mcp = FastMCP("Campus Energy Server")


@mcp.tool()
def total_energy_consumption():
    """Get total campus electricity consumption in kWh."""
    return get_total_energy()


@mcp.tool()
def total_solar_generation():
    """Get total campus solar energy generation in kWh."""
    return get_total_solar()


@mcp.tool()
def highest_consumption_building():
    """Find the building with the highest electricity consumption."""
    return get_highest_consumption_building()


@mcp.tool()
def calculate_bill(units: float, rate: float = 8.0):
    """Calculate an estimated electricity bill."""
    return estimate_electricity_bill(units, rate)


if __name__ == "__main__":
    mcp.run()
