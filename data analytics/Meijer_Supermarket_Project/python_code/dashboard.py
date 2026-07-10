import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned data
df = pd.read_csv("../dataset/cleaned_data.csv")

# Total Sales
total_sales = df['Sales'].sum()

# Total Profit
total_profit = df['Profit'].sum()

print("TOTAL SALES =", total_sales)
print("TOTAL PROFIT =", total_profit)

# Category wise sales
category_sales = df.groupby('Category')['Sales'].sum()

plt.figure(figsize=(8,5))
category_sales.plot(kind='bar', color='skyblue')

plt.title("Category Wise Sales Dashboard")
plt.xlabel("Category")
plt.ylabel("Sales")

plt.tight_layout()

plt.savefig("../dashboard/dashboard_chart.png")

plt.show()