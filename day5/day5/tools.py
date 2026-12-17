import pandas as pd
from ee import calculate_energy_cost, find_highest_consumption

DATA_FILE = "day4_dashboard/campus_energy.csv"


def get_total_energy():
    data = pd.read_csv(DATA_FILE)
    return float(data["Consumption_kWh"].sum())


def get_total_solar():
    data = pd.read_csv(DATA_FILE)
    return float(data["Solar_kWh"].sum())


def get_highest_consumption_building():
    data = pd.read_csv(DATA_FILE)
    return find_highest_consumption(data)


def estimate_electricity_bill(units, rate=8):
    return calculate_energy_cost(units, rate)
