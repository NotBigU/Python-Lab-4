import pandas as pd
from pathlib import Path

n = int(input("Enter the number of records: "))
records = []

# Take input from the user
for i in range(n):
    category, value = input("Enter category and value: ").split()
    records.append([category, value])

# Create DataFrame
df = pd.DataFrame(records, columns=["category", "value"])

# Convert values into numeric data
df["value"] = pd.to_numeric(df["value"], errors="coerce")

# Count missing values
missing = df["value"].isna().sum()

# Replace missing values with their category mean
df["value"] = df["value"].fillna(
    df.groupby("category")["value"].transform("mean")
)

# Calculate category averages
averages = df.groupby("category")["value"].mean()

# Display results
print("Missing Values Filled:", missing)

for category, average in averages.items():
    print(f"{category}: {average:.2f}")

# Save cleaned data
df.to_csv(Path(__file__).parent / "cleaned_data.csv", index=False)