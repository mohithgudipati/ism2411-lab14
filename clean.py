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