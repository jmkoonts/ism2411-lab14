#1. Flagging vs filling feels the most ambiguous because filling invents a value while flagging leaves the gap in place and forces everything down the road to handle it. On real sales data I would want to know why it is missing and not just ignore it.
#2. If someone unfamiliar with the program reads the script and the comments just say drop missing rows or remove 9999 it wouldnt explain the logic behind it. Resising them to be more descriptive would be better. Untracked orders cant be tired to a transaction or a timeline whichh would affect revenue. 
#3. The most suprising thing I saw was the negaitve prices and revenues, as well as outliers like quantity sold being at 9999. Before running describe() it looked like it was straightfoward but it showed a skwewed list of orders with some fillers or mistakes.

import pandas as pd

#Exercise 1: Inspect
df = pd.read_csv("data/messy_sales.csv")

print("--- Info ---")
print(df.info())

print("\n--- Missing Values ---")
print(df.isnull().sum())

print("\n--- First 5 Rows ---")
print(df.head())

#Exercise 2: Standardize column names
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
print("\n--- Exercise 2: Standardized Column Names ---")
print(df.columns.tolist())

#Exercise 3: Handling Missing Values
print("\n--- Exercise 3: Shape Before ---")
print(df.shape)

df = df.dropna(subset=["order_id", "order_date"])

for col in df.select_dtypes(include="number").columns:
    if df[col].isnull().sum() > 0:
        df[col] = df[col].fillna(df[col].mean())

print("--- Shape After ---")
print(df.shape)
print("\n--- Remaining Missing Values ---")
print(df.isnull().sum())

#Exercise 4: Fixing types
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
print("\n--- Exercise 4 ")
print(df["order_date"].isna().sum())

df["unit_price"] = (
    df["unit_price"]
    .astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .str.strip()
    .astype(float)
)

df["quantity_sold"] = df["quantity_sold"].astype(int)
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)

print("\n--- Updated Data Types ---")
print(df.dtypes)

#Exercise 5
print("\n--- Exercise 5: Duplicates ---")
print(df.duplicated().sum())

if df.duplicated().sum() > 0:
    df = df.drop_duplicates()

print("--- Shape After Removing Duplicates ---")
print(df.shape)

#Exercise 6
print("\n--- Exercise 6: Summary ---")
print(df.describe())
df = df[df["quantity_sold"] != 9999]

print("\n--- Shape After Removing Placeholders ---")
print(df.shape)

#Exercise 7 
df.to_csv("data/cleaned_sales.csv", index=False)

reloaded_no_dates = pd.read_csv("data/cleaned_sales.csv")
print("\n--- Exercise 7 ---")
print(reloaded_no_dates.info())

clean_sales_df = pd.read_csv("data/cleaned_sales.csv", parse_dates=["order_date"])
print("\n--- Reloaded with Dates ---")
print(clean_sales_df.info())