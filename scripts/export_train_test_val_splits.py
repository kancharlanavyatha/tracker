"""
SELENE - Export Training, Validation, and Testing Data Splits
-------------------------------------------------------------
Generates explicit static CSV split files for all models:
1. Model 1 (BiLSTM Phase Classifier): Longitudinal cycle time-series (70% Train, 15% Val, 15% Test)
2. Model 2 (XGBoost Strain Capacity): 10,000 biometric instances (7,000 Train, 1,500 Val, 1,500 Test)
3. Model 3 (XGBoost Recovery Hours): Multi-target recovery instances (7,000 Train, 1,500 Val, 1,500 Test)
4. Model 4 (NLP Clinical Intent): 4,000 somatic queries across 8 classes (2,800 Train, 400 Val, 800 Test)
5. Clinical Benchmark: Real human FedCycle cohort (1,665 real cycles / 159 women)

All split files are saved in `training_data/splits/`.
"""

import os
import sys
import csv
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "training_data"
SPLITS_DIR = DATA_DIR / "splits"
SPLITS_DIR.mkdir(parents=True, exist_ok=True)


def split_and_save(input_csv: Path, prefix: str, train_ratio: float = 0.70, val_ratio: float = 0.15, test_ratio: float = 0.15, seed: int = 42):
    if not input_csv.exists():
        print(f"[!] Warning: {input_csv} does not exist.")
        return

    with open(input_csv, "r", encoding="utf-8") as f:
        reader = list(csv.reader(f))
        if not reader:
            return
        header, rows = reader[0], reader[1:]

    random.seed(seed)
    shuffled = list(rows)
    random.shuffle(shuffled)

    n = len(shuffled)
    n_train = int(n * train_ratio)
    n_val = int(n * val_ratio)
    
    train_rows = shuffled[:n_train]
    val_rows = shuffled[n_train:n_train + n_val]
    test_rows = shuffled[n_train + n_val:]

    def write_csv(path: Path, data):
        with open(path, "w", encoding="utf-8", newline="") as out:
            writer = csv.writer(out)
            writer.writerow(header)
            writer.writerows(data)

    p_train = SPLITS_DIR / f"{prefix}_train.csv"
    p_val = SPLITS_DIR / f"{prefix}_val.csv"
    p_test = SPLITS_DIR / f"{prefix}_test.csv"

    write_csv(p_train, train_rows)
    write_csv(p_val, val_rows)
    write_csv(p_test, test_rows)

    print(f"[OK] {prefix.upper()} Splits Saved:")
    print(f"     - Train:      {p_train.name} ({len(train_rows):,} rows / {len(train_rows)/n*100:.1f}%)")
    print(f"     - Validation: {p_val.name} ({len(val_rows):,} rows / {len(val_rows)/n*100:.1f}%)")
    print(f"     - Test:       {p_test.name} ({len(test_rows):,} rows / {len(test_rows)/n*100:.1f}%)")
    print()


def main():
    print("=" * 70)
    print("  SELENE TRAINING / VALIDATION / TEST SPLIT GENERATOR")
    print("  Output Directory: training_data/splits/")
    print("=" * 70)
    print()

    # 1. Model 2 & 3: Strain & Recovery Cohort (10,000 samples)
    strain_csv = DATA_DIR / "synthetic" / "synthetic_biometric_strain_cohort_10k.csv"
    split_and_save(strain_csv, "model2_strain", train_ratio=0.70, val_ratio=0.15, test_ratio=0.15)
    split_and_save(strain_csv, "model3_recovery", train_ratio=0.70, val_ratio=0.15, test_ratio=0.15)

    # 2. Model 1: Longitudinal Cycles (4,200 samples)
    longitudinal_csv = DATA_DIR / "synthetic" / "synthetic_longitudinal_cycles_4200.csv"
    split_and_save(longitudinal_csv, "model1_longitudinal_phase", train_ratio=0.70, val_ratio=0.15, test_ratio=0.15)

    # 3. Model 4: Somatic Clinical Intent (4,000 samples across 8 classes)
    intent_csv = DATA_DIR / "intent" / "somatic_intent_queries_4000.csv"
    split_and_save(intent_csv, "model4_intent", train_ratio=0.70, val_ratio=0.10, test_ratio=0.20)

    print("=" * 70)
    print("  SPLITS GENERATION COMPLETE!")
    print("=" * 70)


if __name__ == "__main__":
    main()
