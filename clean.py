import pandas as pd

#Exercise 1: Inspect
df = pd.read_csv("data/messy_sales.csv")
df.info()
print(df.isnull().sum())

# Data quality issues I observed:
# 1. unit_price is dtype str, which means it is text not a float, because values have $ and , in them.
# 2. customer_id is not there in 362 of 4,800 rows which is about 7.5% of the total.
# 3. order_date is text, and 25 of the dates are missing. Some of the dates are not real dates as well because they contain TBD and Unknown.
# 4. quantity_sold has 94 missing values, so it shows up as float64 instead of int.
# 5. order_id is missing in 31 of the total rows.

# Exercise 2: Standardize column names
df.columns = df.columns.str.lower().str.replace(" ", "_")
print(df.columns.tolist())

# Exercise 3: Handle missing values
print("Shape before:", df.shape)

# Drop the rows with no order_id or order_date. Without them, you can't tell which order it is or when it happened.
#Keep rows with no customer_id, because the sale still happened.
df = df.dropna(subset=["order_id", "order_date"])

#Fill the blank quantity_sold with the average. Only 2% are blank, so the totals will not have too great of a change.
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())

print("Shape after:", df.shape)
print(df[["order_id", "order_date", "quantity_sold"]].isnull().sum())

# Exercise 4: Fix types
# errors="coerce" turns dates it can't read into blanks instead of crashing.
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
print("Dates that became NaT:", df["order_date"].isnull().sum())

# Remove $ and convert it to a number.
df["unit_price"] = df["unit_price"].str.replace("$", "", regex=False)
df["unit_price"] = df["unit_price"].str.replace(",", "", regex=False)
df["unit_price"] = df["unit_price"].astype(float)

# Make quantity_sold a whole number, then add revenue. Price times quantity.
df["quantity_sold"] = df["quantity_sold"].astype(int)
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)
print(df.dtypes)