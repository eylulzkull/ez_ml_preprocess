import pandas as pd
import numpy as np

class ImputationStrategy:
    def apply(self, series: pd.Series) -> pd.Series:
        raise NotImplementedError

class MeanImputation(ImputationStrategy):
    def apply(self, series: pd.Series) -> pd.Series:
        mean_value = series.mean()
        return series.fillna(mean_value)

class MedianImputation(ImputationStrategy):
    def apply(self, series: pd.Series) -> pd.Series:
        median_value = series.median()
        return series.fillna(median_value)

class DataProcessor:
    def __init__(self, strategy: ImputationStrategy):
        self._strategy = strategy

    def set_strategy(self, strategy: ImputationStrategy):
        self._strategy = strategy

    def fill_missing(self, df: pd.DataFrame, column: str) -> pd.DataFrame:
        df_copy = df.copy()
        if column in df_copy.columns:
            df_copy[column] = self._strategy.apply(df_copy[column])
        return df_copy

def recursive_clean_outliers(series: pd.Series, max_loops: int = 3) -> pd.Series:
    if max_loops <= 0 or series.isnull().sum() == len(series):
        return series

    mean = series.mean()
    std = series.std()
    
    cleaned_series = series.mask(np.abs(series - mean) > (1.2 * std))
    
    if cleaned_series.equals(series):
        return series
        
    return recursive_clean_outliers(cleaned_series, max_loops - 1)