import pandas as pd

# Load cleaned dataset
df = pd.read_csv("../dataset/cleaned_data.csv")

# Top Cities
print("\nTOP CITIES")
print(df['City'].value_counts().head())

# Top Customers
print("\nTOP CUSTOMERS")
print(df.groupby('Customer Name')['Sales'].sum().sort_values(ascending=False).head())

# State Wise Sales
print("\nSTATE WISE SALES")
print(df.groupby('State')['Sales'].sum().sort_values(ascending=False))