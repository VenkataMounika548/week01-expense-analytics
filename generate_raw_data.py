import pandas as pd


def create_raw_expenses(output_path: str = "expenses.csv") -> pd.DataFrame:
    """Create 12 fictional college club expense records including edge cases."""
    rows = [
        ("CLB-101", "events", 1200, "Workshop banner printing"),
        ("CLB-102", "events", 300, "Guest speaker refreshments"),
        ("CLB-103", "travel", 550, "Inter-college hackathon cab"),
        ("CLB-104", "supplies", 450, "Soldering kits and wires"),
        ("CLB-104", "supplies", 450, "Soldering kits and wires"),  # Accidental duplicate import
        ("CLB-105", "supplies", 250, "Chart paper and markers"),
        ("CLB-106", "events", 1500, "Auditorium sound rental"),
        ("CLB-107", "travel", None, "Faculty coordinator transit"),  # Missing receipt amount
        ("CLB-108", "travel", 400, "Courier and logistics"),
        ("CLB-109", "events", 300, "Volunteer snacks"),  # Legitimate same-amount order
        ("CLB-110", "supplies", "600", "Arduino starter boards"),  # Text-stored number
        ("CLB-111", "events", 850, "Certificate printing"),
    ]
    df = pd.DataFrame(rows, columns=["transaction_id", "category", "amount", "description"])
    df.to_csv(output_path, index=False)
    return df


if __name__ == "__main__":
    raw_df = create_raw_expenses()
    print(f"Saved {len(raw_df)} raw rows to expenses.csv")
