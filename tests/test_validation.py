import pandas as pd
import pytest
from mahacrimelens.validation import load_and_validate_csv, DatasetValidationError

def test_valid_csv_loads(tmp_path):
    path = tmp_path / "valid.csv"
    pd.DataFrame([{
        "year": 2024, "district": "Demo District",
        "crime_category": "Theft", "cases": 12
    }]).to_csv(path, index=False)
    df = load_and_validate_csv(path)
    assert len(df) == 1
    assert int(df.loc[0, "cases"]) == 12

def test_negative_cases_rejected(tmp_path):
    path = tmp_path / "bad.csv"
    pd.DataFrame([{
        "year": 2024, "district": "Demo District",
        "crime_category": "Theft", "cases": -1
    }]).to_csv(path, index=False)
    with pytest.raises(DatasetValidationError):
        load_and_validate_csv(path)

def test_missing_column_rejected(tmp_path):
    path = tmp_path / "bad.csv"
    pd.DataFrame([{"year": 2024, "district": "Demo"}]).to_csv(path, index=False)
    with pytest.raises(DatasetValidationError):
        load_and_validate_csv(path)
