from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

ALLOWED_CATEGORIES = {"events", "supplies", "travel"}


def clean_expense_table(
    raw_df: pd.DataFrame,
    allowed_categories: set[str] = ALLOWED_CATEGORIES,
) -> tuple[pd.DataFrame, pd.Series, dict]:
    """Validate, deduplicate, impute, and summarize club expenses."""
    if raw_df.empty:
        raise ValueError("Input expense table is empty; cannot compute category totals.")

    df = raw_df.copy()
    df["category"] = df["category"].astype(str).str.strip().str.lower()

    # Check data contract for unexpected categories
    unexpected = set(df["category"].unique()) - allowed_categories
    if unexpected:
        raise ValueError(f"Unexpected categories found: {sorted(unexpected)}")

    # Coerce text numbers to numeric floats
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce")

    if (df["amount"].dropna() < 0).any():
        raise ValueError("Negative expense amounts violate the data contract.")

    initial_rows = len(df)

    # Remove only accidental double-imports sharing the same transaction_id
    df = df.drop_duplicates(subset=["transaction_id"], keep="first").copy()
    duplicates_removed = initial_rows - len(df)

    missing_count = int(df["amount"].isna().sum())
    observed_amounts = df["amount"].dropna().to_numpy(dtype=float)
    if observed_amounts.size == 0:
        raise ValueError("All amount values are missing; median imputation is impossible.")

    median_val = float(np.median(observed_amounts))

    df["is_imputed"] = df["amount"].isna()
    df["amount"] = df["amount"].fillna(median_val)

    summary = df.groupby("category")["amount"].sum().sort_values(ascending=False)
    clean_amounts = df["amount"].to_numpy(dtype=float)

    audit = {
        "initial_rows": initial_rows,
        "clean_rows": len(df),
        "duplicates_removed": duplicates_removed,
        "missing_imputed": missing_count,
        "imputed_value": median_val,
        "mean_expense": round(float(np.mean(clean_amounts)), 2),
        "grand_total": float(np.sum(clean_amounts)),
    }
    return df, summary, audit


def save_category_chart(summary: pd.Series, output_path: str = "category_totals.png") -> None:
    """Plot and save a labeled bar chart of total expenses by category."""
    fig, ax = plt.subplots(figsize=(7, 4.5))
    bars = ax.bar(summary.index.str.title(), summary.values, color=["#2b5c8f", "#3a86a8", "#68b0ab"])
    ax.set_title("College Club Expenses by Category (Cleaned)", fontsize=12, pad=12)
    ax.set_xlabel("Expense Category", fontsize=10)
    ax.set_ylabel("Total Amount (INR)", fontsize=10)
    ax.set_ylim(0, summary.max() * 1.18)

    for bar in bars:
        height = bar.get_height()
        ax.annotate(
            f"INR {height:,.0f}",
            xy=(bar.get_x() + bar.get_width() / 2, height),
            xytext=(0, 4),
            textcoords="offset points",
            ha="center",
            va="bottom",
            fontsize=9,
        )

    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close(fig)


def main() -> None:
    raw_path = Path("expenses.csv")
    if not raw_path.exists():
        raise FileNotFoundError("expenses.csv not found. Run generate_raw_data.py first.")

    raw_df = pd.read_csv(raw_path)
    clean_df, summary, audit = clean_expense_table(raw_df)

    clean_df.to_csv("clean.csv", index=False)
    save_category_chart(summary, "category_totals.png")

    print("=== Audit Summary ===")
    for key, value in audit.items():
        print(f"{key}: {value}")

    print("\n=== Category Totals (INR) ===")
    print(summary.to_string())

    assert Path("clean.csv").exists()
    assert Path("category_totals.png").exists()


if __name__ == "__main__":
    main()
