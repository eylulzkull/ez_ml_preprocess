import pandas as pd
import numpy as np
import ez_ml_preprocess as ez

data = {
    "yas": [25, np.nan, 30, 22, 120, 28, np.nan, 35, 26, -50],
    "maas": [5000, 6000, np.nan, 4500, 5200, np.nan, 7000, 5800, 6200, 4800]
}
df = pd.DataFrame(data)
print("--- Ilk Ham Veri ---")
print(df)
print("\n" + "="*40 + "\n")

processor_mean = ez.DataProcessor(ez.MeanImputation())
processor_median = ez.DataProcessor(ez.MedianImputation())

df_filled = processor_mean.fill_missing(df, "yas")
df_filled = processor_median.fill_missing(df_filled, "maas")
print("--- Bosluklari Doldurulmus Veri ---")
print(df_filled)
print("\n" + "="*40 + "\n")

df_filled["yas"] = ez.recursive_clean_outliers(df_filled["yas"])
print("--- Outlier Ayiklanmis Veri ---")
print(df_filled)
