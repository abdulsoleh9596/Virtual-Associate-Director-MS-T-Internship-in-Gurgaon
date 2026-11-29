"""
Week 4: cGMP Quality Control (QC) Batch Release & Automated OOS Trigger Engine
Product: Rosuvastatin Calcium API (USP/EP/IP Monograph Grade)
"""

import pandas as pd

QC_SPECIFICATIONS = {
    "Assay_Anhydrous_Pct": (98.5, 101.5),
    "Anti_Isomer_Impurity_Pct": (0.0, 0.15),
    "Single_Unknown_Impurity_Pct": (0.0, 0.10),
    "NDSRI_Nitrosamine_ppm": (0.0, 0.03),
    "Residual_IPA_ppm": (0.0, 5000.0),
    "Palladium_Elemental_ppm": (0.0, 10.0),
    "PSD_D90_Microns": (0.0, 85.0),
    "Bacterial_Endotoxins_EU_mg": (0.0, 0.25)
}

def evaluate_batch_coa(batch_records):
    results = []
    for batch in batch_records:
        batch_id = batch["Batch_ID"]
        oos_flags = []
        for param, (low, high) in QC_SPECIFICATIONS.items():
            val = batch[param]
            if not (low <= val <= high):
                oos_flags.append(f"{param}={val} (Spec: {low}-{high})")

        status = "QA RELEASED (CoA Approved)" if not oos_flags else "OOS QUARANTINE HOLD (Phase I/II Triggered)"
        results.append({
            "Batch_ID": batch_id,
            "Disposition_Status": status,
            "OOS_Deviations": "; ".join(oos_flags) if oos_flags else "None"
        })

    res_df = pd.DataFrame(results)
    print("=== cGMP QC BATCH RELEASE & OOS ESCALATION LOG ===")
    print(res_df.to_string(index=False))

if __name__ == "__main__":
    sample_batches = [
        {
            "Batch_ID": "RSV-2026-001",
            "Assay_Anhydrous_Pct": 99.8,
            "Anti_Isomer_Impurity_Pct": 0.06,
            "Single_Unknown_Impurity_Pct": 0.04,
            "NDSRI_Nitrosamine_ppm": 0.008,
            "Residual_IPA_ppm": 1420.0,
            "Palladium_Elemental_ppm": 2.1,
            "PSD_D90_Microns": 68.5,
            "Bacterial_Endotoxins_EU_mg": 0.08
        },
        {
            "Batch_ID": "RSV-2026-002",
            "Assay_Anhydrous_Pct": 99.4,
            "Anti_Isomer_Impurity_Pct": 0.09,
            "Single_Unknown_Impurity_Pct": 0.14,  # Breaches <= 0.10% ICH Q3A limit
            "NDSRI_Nitrosamine_ppm": 0.011,
            "Residual_IPA_ppm": 1850.0,
            "Palladium_Elemental_ppm": 3.0,
            "PSD_D90_Microns": 74.0,
            "Bacterial_Endotoxins_EU_mg": 0.10
        }
    ]
    evaluate_batch_coa(sample_batches)
