import streamlit as st
import pandas as pd

def show_dashboard():

    st.title("⚡ Campus Energy Analytics")

    data = pd.read_csv("campus_energy.csv")

    st.subheader("Building-wise Energy Consumption")

    st.bar_chart(
        data,
        x="Building",
        y="Consumption_kWh"
    )

    st.subheader("Solar Energy Generation")

    st.line_chart(
        data,
        x="Date",
        y="Solar_kWh"
    )

    total_energy = data["Consumption_kWh"].sum()
    total_solar = data["Solar_kWh"].sum()

    col1, col2 = st.columns(2)

    col1.metric("Total Energy Consumption", f"{total_energy} kWh")
    col2.metric("Total Solar Generation", f"{total_solar} kWh")
