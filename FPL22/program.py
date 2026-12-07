
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

folder = Path(__file__).parent

n = int(input("Enter the number of records: "))
records = []

# Validate number of records
if not 2 <= n <= 50:
    print("Invalid number of records")
    exit()

# Take sales data
for i in range(n):
    label, sales = input("Enter label and sales: ").split()
    records.append([label, float(sales)])

# Create DataFrame
df = pd.DataFrame(records, columns=["Label", "Sales"])

# Create line chart using Matplotlib
plt.figure(figsize=(8, 5))
plt.plot(range(n), df["Sales"], marker="o")
plt.xticks(range(n), df["Label"])
plt.title("Sales Line Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig(folder / "sales_line.png")
plt.close()

# Create bar chart using Seaborn
plt.figure(figsize=(8, 5))
sns.barplot(x=list(range(n)), y=df["Sales"])
plt.xticks(range(n), df["Label"])
plt.title("Sales Bar Chart")
plt.xlabel("Label")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig(folder / "sales_bar.png")
plt.close()

# Calculate total and highest sales
total = df["Sales"].sum()
highest = df.loc[df["Sales"].idxmax()]

print(f"Total Sales: {total:.2f}")
print(f"Highest Sales: {highest['Label']} {highest['Sales']:.2f}")
