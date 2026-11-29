"""
Week 2: Process Optimization & Discounted Cash Flow (DCF) Cost-Benefit Analysis
Process: Conversion of Batch Cooling Crystallization to Continuous MSMPR + PAT + Pervaporation
"""

import numpy as np
import pandas as pd

def run_process_optimization_cba(discount_rate=0.10):
    # Process Engineering Comparison
    annual_crude_api_mt = 53.15
    legacy_yield = 0.835
    optimized_yield = 0.903
    api_price_per_kg = 240.0

    incremental_api_mt = annual_crude_api_mt * (optimized_yield - legacy_yield)
    annual_yield_revenue_gain = incremental_api_mt * 1000.0 * api_price_per_kg

    # 5-Year Cash Flow Model
    years = [0, 1, 2, 3, 4, 5]
    capex = [-1_450_000, 0, 0, 0, 0, 0]
    yield_gains = [0, 782_400, 782_400, 820_000, 820_000, 860_000]
    solvent_savings = [0, 312_000, 312_000, 325_000, 325_000, 340_000]
    rework_savings = [0, 95_000, 95_000, 98_000, 98_000, 102_000]
    opex_maintenance = [0, -115_000, -115_000, -120_000, -120_000, -125_000]

    cf_df = pd.DataFrame({
        "Year": years,
        "CAPEX": capex,
        "Yield_Gain_USD": yield_gains,
        "Solvent_Savings_USD": solvent_savings,
        "Rework_Elimination_USD": rework_savings,
        "PAT_OPEX_USD": opex_maintenance
    })

    cf_df["Net_Cash_Flow"] = cf_df.iloc[:, 1:].sum(axis=1)
    cf_df["Discount_Factor"] = [(1 / ((1 + discount_rate) ** y)) for y in years]
    cf_df["Discounted_CF"] = np.round(cf_df["Net_Cash_Flow"] * cf_df["Discount_Factor"], 2)
    cf_df["Cumulative_Discounted_CF"] = np.round(cf_df["Discounted_CF"].cumsum(), 2)

    npv = cf_df["Discounted_CF"].sum()
    payback_months = (1_450_000 / cf_df.loc[1, "Net_Cash_Flow"]) * 12.0

    print("=== 5-YEAR PROCESS OPTIMIZATION COST-BENEFIT SCHEDULE ===")
    print(cf_df[["Year", "Net_Cash_Flow", "Discounted_CF", "Cumulative_Discounted_CF"]].to_string(index=False))
    print(f"\nIncremental Annual API Output : +{incremental_api_mt:.2f} MT/year")
    print(f"Net Present Value (NPV @ 10%) : ${npv:,.2f}")
    print(f"Simple Payback Period         : {payback_months:.1f} months")

if __name__ == "__main__":
    run_process_optimization_cba()
