import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("../dataset/cleaned_data.csv")

# Category Wise Sales
sales_data = df.groupby('Category')['Sales'].sum()

# Create chart
plt.figure(figsize=(10,5))

sales_data.plot(kind='bar')

plt.title("Category Wise Sales")
plt.xlabel("Category")
plt.ylabel("Sales")

# Save chart
plt.savefig("../charts/category_sales.png")

# Display chart
plt.show()

print("Chart created successfully")


