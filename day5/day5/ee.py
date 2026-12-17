def calculate_energy_cost(units, rate):
    return units * rate


def calculate_daily_energy(power_watts, hours):
    return (power_watts * hours) / 1000


def calculate_monthly_energy(daily_units, days=30):
    return daily_units * days


def calculate_carbon_emission(units, emission_factor=0.82):
    return units * emission_factor


def find_highest_consumption(data):
    return data.groupby("Building")["Consumption_kWh"].sum().idxmax()
