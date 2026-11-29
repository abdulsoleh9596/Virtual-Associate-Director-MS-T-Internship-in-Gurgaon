"""
Week 3: ICH Q9(R1) Quality Risk Management (QRM) & FMEA Risk Engine
Scenario: High-Potency Anti-Diabetic API Campaign Scale-Up in Multi-Product Train
"""

import pandas as pd

def classify_rpn(rpn):
    if rpn >= 60:
        return "CRITICAL"
    elif rpn >= 40:
        return "HIGH"
    elif rpn >= 21:
        return "MODERATE"
    return "LOW (ACCEPTABLE)"

def evaluate_qrm_fmea():
    risks = [
        {
            "Risk_ID": "R1",
            "Failure_Mode": "N-Nitrosamine (NDSRI) Impurity Formation",
            "S_Init": 5, "P_Init": 4, "D_Init": 4,
            "Mitigation": "Nitrite-free water (<0.05 ppm) + Ascorbic acid scavenger + LC-MS/MS LOQ <= 10% AI",
            "S_Res": 5, "P_Res": 1, "D_Res": 3
        },
        {
            "Risk_ID": "R2",
            "Failure_Mode": "Cross-Contamination in Shared Centrifuge/Dryer",
            "S_Init": 5, "P_Init": 3, "D_Init": 4,
            "Mitigation": "Dedicated PTFE gaskets/hoses + Automated CIP validated via TOC & UPLC HBEL swabs",
            "S_Res": 5, "P_Res": 1, "D_Res": 2
        },
        {
            "Risk_ID": "R3",
            "Failure_Mode": "Cryogenic Brine Chiller Excursion (>-5 C)",
            "S_Init": 4, "P_Init": 4, "D_Init": 3,
            "Mitigation": "N+1 duty-standby chillers + automated PLC reagent dosing interlock at -10 C",
            "S_Res": 4, "P_Res": 1, "D_Res": 3
        },
        {
            "Risk_ID": "R4",
            "Failure_Mode": "Undesired Polymorph Form-II Nucleation",
            "S_Init": 4, "P_Init": 3, "D_Init": 3,
            "Mitigation": "Validated Form-I seeding (1.5% w/w) + inline Raman polymorphic verification",
            "S_Res": 4, "P_Res": 1, "D_Res": 3
        },
        {
            "Risk_ID": "R5",
            "Failure_Mode": "KSM Chiral Enantiomeric Purity Drift",
            "S_Init": 4, "P_Init": 2, "D_Init": 3,
            "Mitigation": "100% incoming vendor lot verification via Chiral HPLC prior to warehouse release",
            "S_Res": 4, "P_Res": 1, "D_Res": 2
        }
    ]

    df = pd.DataFrame(risks)
    df["Initial_RPN"] = df["S_Init"] * df["P_Init"] * df["D_Init"]
    df["Initial_Tier"] = df["Initial_RPN"].apply(classify_rpn)
    df["Residual_RPN"] = df["S_Res"] * df["P_Res"] * df["D_Res"]
    df["Residual_Tier"] = df["Residual_RPN"].apply(classify_rpn)
    df["Risk_Reduction_Pct"] = ((df["Initial_RPN"] - df["Residual_RPN"]) / df["Initial_RPN"] * 100.0).round(1)

    print("=== ICH Q9 FMEA RISK REDUCTION MATRIX ===")
    print(df[["Risk_ID", "Failure_Mode", "Initial_RPN", "Initial_Tier", "Residual_RPN", "Residual_Tier", "Risk_Reduction_Pct"]].to_string(index=False))

if __name__ == "__main__":
    evaluate_qrm_fmea()
