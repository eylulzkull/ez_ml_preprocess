ez_ml_preprocess
A modular, lightweight Python library designed for automated Machine Learning data preprocessing, missing value imputation, and outlier cleaning.

Installation
You can install the library locally in editable mode using the following command:
pip install -e .
import pandas as pd
import numpy as np
import ez_ml_preprocess as ez

# Prepare sample messy data
data = {
    "yas": [25, np.nan, 30, 22, 120, 28, np.nan, 35, 26, -50],
    "maas": [5000, 6000, np.nan, 4500, 5200, np.nan, 7000, 5800, 6200, 4800]
}
df = pd.DataFrame(data)

# 1. Strategy Pattern for Imputation
processor_mean = ez.DataProcessor(ez.MeanImputation())
processor_median = ez.DataProcessor(ez.MedianImputation())

df_filled = processor_mean.fill_missing(df, "yas")
df_filled = processor_median.fill_missing(df_filled, "maas")

# 2. Recursive Outlier Cleaning
df_filled["yas"] = ez.recursive_clean_outliers(df_filled["yas"])

print(df_filled)
How 6 Course Learning Outcomes Are Met
1. Object-Oriented Programming (OOP)
Implementation: Located in data.py and core.py.

Details: We utilized encapsulation, inheritance, and polymorphism. BaseLoader serves as an abstract base class, and specialized loaders (CSVLoader, JSONLoader) inherit from it to implement distinct data loading mechanisms.

2. Functional Programming
Implementation: Located in utils.py (specifically apply_pipeline).

Details: The apply_pipeline function acts as a higher-order function. It accepts a list of pure functions and sequentially applies them to a DataFrame without mutating the original state globally, ensuring side-effect-free data transformation.

3. Concurrency
Implementation: Located in data.py (specifically parallel_load_datasets).

Details: We implemented multi-threading using the threading module to fetch and load multiple datasets simultaneously, significantly optimizing I/O bound operations.

4. Recursion / Dynamic Programming
Implementation: Located in core.py (specifically recursive_clean_outliers).

Details: The algorithm cleans distribution outliers recursively. It recalculates the standard deviation and clips extreme data points iteratively until either the maximum depth (base case) is reached or no more outliers are found.

5. SOLID Principles
Implementation: Demonstrated across the structure.

Details:

Single Responsibility Principle (SRP): DataLoaderFactory is only responsible for creation, while DataProcessor handles computations.

Open/Closed Principle (OCP): New imputation strategies can be added easily by extending ImputationStrategy without modifying existing processor logic.

6. Architectural & Design Patterns
Implementation: Located in data.py and core.py.

Details:

Factory Pattern: Implemented via DataLoaderFactory to cleanly instantiate file loaders dynamically based on file type strings.

Strategy Pattern: Implemented via ImputationStrategy, MeanImputation, and MedianImputation to seamlessly switch missing-value handling behaviors at runtime.