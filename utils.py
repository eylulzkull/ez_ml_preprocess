import pandas as pd

def apply_pipeline(df: pd.DataFrame, functions_list: list) -> pd.DataFrame:
    data = df.copy()
    for func in functions_list:
        data = func(data)
    return data