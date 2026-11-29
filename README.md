# 🧪 MS&T - TAPI Pharmaceutical Operations & Quality Analytics Suite

**Author:** Abdul Soleh  
**Role:** Associate Director, MS&T - TAPI (Gurgaon)  
**Domain:** Active Pharmaceutical Ingredient (API) Manufacturing Science & Technology  

## 📌 Overview
This repository contains quantitative modeling, process optimization Cost-Benefit Analysis (CBA), ICH Q9 Quality Risk Management (FMEA), and cGMP Quality Control / OOS compliance scripts developed for the **Virtual Associate Director, MS&T Internship**.

## 📂 Repository Modules
* **`week1_forecasting/01_capacity_demand_forecast.py`**: Models a 12-month rolling API market demand vs. validated unit capacity forecast (182.6 MT demand vs. 195.5 MT capacity) and calculates quarterly Key Starting Material (KSM) safety stock requirements.
* **`week2_process_optimization/02_msmpr_pat_cost_benefit.py`**: Simulates converting legacy batch cooling crystallization into a PAT-enabled continuous MSMPR cascade with pervaporation solvent recovery, computing a 5-year Discounted Cash Flow (DCF) NPV of +$2.75M.
* **`week3_risk_management/03_ich_q9_fmea_risk_engine.py`**: Implements an ICH Q9(R1) Failure Modes and Effects Analysis (FMEA) engine calculating initial vs. residual Risk Priority Numbers (RPNs) for nitrosamine (NDSRI) control, shared-equipment cross-contamination, and cryogenic excursions.
* **`week4_quality_compliance/04_qc_specifications_and_oos_tracker.py`**: Automates cGMP Certificate of Analysis (CoA) specification checks across USP/ICH Critical Quality Attributes and triggers Phase I/II Out-of-Specification (OOS) lot quarantine alerts.

## 🚀 How to Run
```bash
git clone [https://github.com/](https://github.com/)<your-username>/mst-tapi-pharma-operations.git
cd mst-tapi-pharma-operations
pip install -r requirements.txt

python week1_forecasting/01_capacity_demand_forecast.py
python week2_process_optimization/02_msmpr_pat_cost_benefit.py
python week3_risk_management/03_ich_q9_fmea_risk_engine.py
python week4_quality_compliance/04_qc_specifications_and_oos_tracker.py
