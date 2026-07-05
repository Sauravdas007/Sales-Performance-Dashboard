import pandas as pd


def print_summary(df, name):
    print(f"\n{'=' * 60}")
    print(f"{name}")
    print(f"{'=' * 60}")
    print(f"Rows      : {len(df)}")
    print(f"Columns   : {len(df.columns)}")
    print(f"Duplicates: {df.duplicated().sum()}")
    print(f"Missing Values:\n{df.isnull().sum()}")


def save_quality_report(report, output_path):
    pd.DataFrame(report).to_csv(output_path, index=False)