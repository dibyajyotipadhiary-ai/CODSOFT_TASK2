import pandas as pd

# Load the dataset
df = pd.read_csv("data/employees.csv")

# Show first 5 rows
print("===== First 5 Rows =====")
print(df.head())

# Dataset information
print("\n===== Dataset Information =====")
df.info()

# Missing values
print("\n===== Missing Values =====")
print(df.isnull().sum())

# Remove duplicate rows
df = df.drop_duplicates()

# Fill missing values
df = df.ffill()

# Summary statistics
print("\n===== Summary Statistics =====")
print(df.describe(include="all"))

# Save cleaned dataset
df.to_csv("cleaned_employees.csv", index=False)

print("\n✅ Cleaned dataset saved successfully as cleaned_employees.csv")