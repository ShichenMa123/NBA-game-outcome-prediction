from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

df = pd.read_csv(
    ROOT / "processed_data_enhanced.csv",
    dtype={"GAME_ID": str},
    parse_dates=["GAME_DATE"]
)


# Test 1: Data quality
def test_data_quality():
    assert len(df) == 7192
    assert not df.isna().any().any()
    assert not df.duplicated(["SEASON", "GAME_ID"]).any()


# Test 2: Temporal train-test split
def test_temporal_split():
    train = df[~df["SEASON"].isin(["2024-25", "2025-26"])]
    test = df[df["SEASON"].isin(["2024-25", "2025-26"])]

    assert len(train) == 5050
    assert len(test) == 2142
    assert train["GAME_DATE"].max() < test["GAME_DATE"].min()


# Test 3: Prediction target consistency
def test_prediction_targets():
    margin = df["HOME_PTS"] - df["AWAY_PTS"]

    assert (df["ACTUAL_MARGIN"] == margin).all()
    assert (df["HOME_WIN"] == (margin > 0).astype(int)).all()