import pandas as pd

def test_stock_table_has_expected_columns():
    df = pd.read_csv("data.csv")
    expected = {"date", "product", "opening_stock", "sold", "closing_stock", "notes"}
    assert expected.issubset(df.columns)

def test_stock_numbers_are_not_negative():
    df = pd.read_csv("data.csv")
    assert (df[["opening_stock", "sold", "closing_stock"]] >= 0).all().all()
