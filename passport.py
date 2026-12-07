"""Data passport: the whole dataset in one table (one row per column)."""
import pandas as pd

DATA_URL = (
    "https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/"
    "master/data/Telco-Customer-Churn.csv"
)


def passport(table: pd.DataFrame) -> pd.DataFrame:
    """For each column: dtype, missing count, missing share (%), unique count, example."""
    return pd.DataFrame({
        "тип": table.dtypes.astype(str),
        "пропусков": table.isna().sum(),
        "доля, %": (table.isna().mean() * 100).round(1),
        "разных": table.nunique(),
        "пример": table.iloc[0],
    })


if __name__ == "__main__":
    raw = pd.read_csv(DATA_URL)
    pd.set_option("display.width", 200)
    print(raw.shape)
    print(passport(raw))
    # The passport shows no NaN, but TotalCharges is text: hidden blanks.
    blanks = raw.select_dtypes(exclude="number").apply(
        lambda s: s.astype(str).str.strip().eq("").sum()
    )
    print("\nHidden blanks (empty / whitespace-only strings):")
    print(blanks[blanks > 0])
