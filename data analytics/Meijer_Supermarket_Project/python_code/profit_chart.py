import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("../dataset/cleaned_data.csv")

# Profit by Category
profit_data = df.groupby('Category')['Profit'].sum()

# Create chart
plt.figure(figsize=(10,5))

profit_data.plot(kind='bar', color='green')

plt.title("Category Wise Profit")
plt.xlabel("Category")
plt.ylabel("Profit")

# Save chart
plt.savefig("../charts/category_profit.png")

# Show chart
plt.show()

print("Profit chart created successfully")