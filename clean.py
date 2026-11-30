import pandas as pd

#Exercise 1: Inspect
df = pd.read_csv("data/messy_sales.csv")

print("--- Info ---")
print(df.info())

print("\n--- Missing Values ---")
print(df.isnull().sum())

print("\n--- First 5 Rows ---")
print(df.head())
