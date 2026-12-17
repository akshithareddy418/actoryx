
from fastapi import FastAPI

app = FastAPI(
    title="Campus Energy Calculator API",
    description="API for calculating campus electricity consumption and cost.",
    version="1.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to Campus Energy Calculator API"
    }


@app.get("/calculate-cost")
def calculate_cost(units: float, rate: float = 8.0):
    total_cost = units * rate

    return {
        "units": units,
        "rate_per_unit": rate,
        "total_cost": total_cost
    }


@app.get("/daily-energy")
def daily_energy(power_watts: float, hours: float):
    energy = (power_watts * hours) / 1000

    return {
        "power_watts": power_watts,
        "hours": hours,
        "daily_energy_kwh": energy
    }


@app.get("/monthly-energy")
def monthly_energy(daily_units: float, days: int = 30):
    total_energy = daily_units * days

    return {
        "daily_units": daily_units,
        "days": days,
        "monthly_energy_kwh": total_energy
    }
