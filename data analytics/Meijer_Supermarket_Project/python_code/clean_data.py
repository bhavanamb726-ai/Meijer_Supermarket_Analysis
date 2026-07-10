import pandas as pd

# Load dataset
df = pd.read_csv("../dataset/Supermart Grocery Sales - Retail Analytics Dataset.csv")

# Remove duplicate rows
df = df.drop_duplicates()

# Remove missing values
df = df.dropna()

# Save cleaned dataset
df.to_csv("../dataset/cleaned_data.csv", index=False)

print("Data cleaning completed")
print("Cleaned dataset saved")