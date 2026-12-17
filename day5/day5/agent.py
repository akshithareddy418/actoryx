from tools import (
    get_total_energy,
    get_total_solar,
    get_highest_consumption_building
)

from llm import ask_llm


def run_agent(question):

    energy = get_total_energy()
    solar = get_total_solar()
    highest = get_highest_consumption_building()

    context = f"""
    Campus Energy Information:
    Total electricity consumption: {energy} kWh
    Total solar generation: {solar} kWh
    Highest consuming building: {highest}
    """

    prompt = f"""
    You are an AI Campus Energy Assistant.

    Use the following campus information:
    {context}

    Answer the user's question:
    {question}
    """

    return ask_llm(prompt)
