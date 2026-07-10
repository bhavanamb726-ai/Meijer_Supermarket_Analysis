import pandas as pd

# Load cleaned dataset
df = pd.read_csv("../dataset/cleaned_data.csv")

# Total Sales
print("TOTAL SALES")
print(df['Sales'].sum())

# Total Profit
print("\nTOTAL PROFIT")
print(df['Profit'].sum())

# Category Wise Sales
print("\nCATEGORY WISE SALES")
print(df.groupby('Category')['Sales'].sum())