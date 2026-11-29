"""
Week 1: 12-Month API Production, Demand, and Resource Forecasting Model
Role: Associate Director, MS&T - TAPI (Unit-IV Gurgaon)
Author: Abdul Soleh
"""

import pandas as pd
import numpy as np

def generate_12_month_forecast():
    months = [f"M{i}" for i in range(1, 13)]
    quarters = ["Q1"]*3 + ["Q2"]*3 + ["Q3"]*3 + ["Q4"]*3
    demand_mt = [12.5, 13.0, 13.2, 14.0, 14.5, 15.0, 15.2, 16.0, 16.5, 17.0, 17.5, 18.2]
    validated_capacity_mt = [14.0, 14.0, 14.0, 15.5, 15.5, 15.5, 17.0, 17.0, 17.0, 18.5, 18.5, 19.0]

    df = pd.DataFrame({
        "Month": months,
        "Quarter": quarters,
        "Forecast_Demand_MT": demand_mt,
        "Validated_Capacity_MT": validated_capacity_mt
    })

    df["Utilization_Pct"] = np.round((df["Forecast_Demand_MT"] / df["Validated_Capacity_MT"]) * 100.0, 1)
    df["Buffer_Capacity_MT"] = np.round(df["Validated_Capacity_MT"] - df["Forecast_Demand_MT"], 2)
    # KSM requirement assuming 1.45 kg KSM per 1 kg finished API + 20% safety stock
    df["Required_KSM_MT"] = np.round(df["Forecast_Demand_MT"] * 1.45 * 1.20, 2)

    quarterly_summary = df.groupby("Quarter", as_index=False).agg({
        "Forecast_Demand_MT": "sum",
        "Validated_Capacity_MT": "sum",
        "Buffer_Capacity_MT": "sum",
        "Required_KSM_MT": "sum"
    })
    quarterly_summary["Utilization_Pct"] = np.round(
        (quarterly_summary["Forecast_Demand_MT"] / quarterly_summary["Validated_Capacity_MT"]) * 100.0, 1
    )

    print("=== UNIT-IV 12-MONTH MONTHLY FORECAST ===")
    print(df.to_string(index=False))
    print("\n=== QUARTERLY CAPACITY & KSM SUMMARY ===")
    print(quarterly_summary.to_string(index=False))
    print(f"\nAnnual Output Forecast: {df['Forecast_Demand_MT'].sum():.1f} MT | Validated Capacity: {df['Validated_Capacity_MT'].sum():.1f} MT")

if __name__ == "__main__":
    generate_12_month_forecast()
