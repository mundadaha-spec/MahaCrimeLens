from pathlib import Path
import pandas as pd

REQUIRED_COLUMNS = {"year", "district", "crime_category", "cases"}

class DatasetValidationError(ValueError):
    """Raised when an input dataset does not meet the documented schema."""

def load_and_validate_csv(path: str | Path) -> pd.DataFrame:
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"Dataset not found: {path}")

    df = pd.read_csv(path)
    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise DatasetValidationError(
            "Missing required column(s): " + ", ".join(sorted(missing))
        )

    df = df[list(sorted(REQUIRED_COLUMNS))].copy()
    if df.empty:
        raise DatasetValidationError("Dataset is empty.")

    df["year"] = pd.to_numeric(df["year"], errors="coerce")
    df["cases"] = pd.to_numeric(df["cases"], errors="coerce")

    if df[["year", "cases"]].isna().any().any():
        raise DatasetValidationError("year and cases must contain valid numbers.")
    if (df["year"] % 1 != 0).any():
        raise DatasetValidationError("year must contain whole numbers.")
    if (df["cases"] % 1 != 0).any():
        raise DatasetValidationError("cases must contain whole numbers.")
    if (df["cases"] < 0).any():
        raise DatasetValidationError("cases cannot be negative.")

    for col in ("district", "crime_category"):
        df[col] = df[col].astype("string").str.strip()
        if df[col].isna().any() or (df[col] == "").any():
            raise DatasetValidationError(f"{col} cannot contain blank values.")

    df["year"] = df["year"].astype(int)
    df["cases"] = df["cases"].astype(int)

    if df.duplicated(["year", "district", "crime_category"]).any():
        raise DatasetValidationError(
            "Duplicate year/district/crime_category rows found. Aggregate them first."
        )
    return df.sort_values(["year", "district", "crime_category"]).reset_index(drop=True)
