import streamlit as st
from dashboard import show_dashboard
from ee import calculate_energy_cost

st.set_page_config(
    page_title="Campus Energy Management",
    page_icon="⚡",
    layout="wide"
)

st.title("⚡ Campus Energy Management System")

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Page",
    ["Home", "Energy Analytics", "Electricity Bill"]
)

if page == "Home":

    st.header("Welcome to Campus Energy Management")

    st.write(
        "Monitor campus electricity consumption, "
        "solar generation and estimated electricity costs."
    )

elif page == "Energy Analytics":

    show_dashboard()

elif page == "Electricity Bill":

    st.header("Electricity Bill Calculator")

    units = st.number_input(
        "Enter electricity consumption (kWh)",
        min_value=0.0,
        value=500.0
    )

    rate = st.number_input(
        "Enter cost per unit (₹)",
        min_value=0.0,
        value=8.0
    )

    bill = calculate_energy_cost(units, rate)

    st.metric("Estimated Electricity Bill", f"₹{bill:,.2f}")
