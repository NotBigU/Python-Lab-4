
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

folder = Path(__file__).parent

n = int(input("Enter the number of records: "))
records = []

# Take sales records
for i in range(n):
    product, category, quantity, price = input(
        "Enter product, category, quantity and price: "
    ).split()

    records.append([
        product, category, int(quantity), float(price)
    ])

# Create DataFrame
df = pd.DataFrame(records, columns=[
    "Product", "Category", "Quantity", "Price"
])

# Calculate revenue for each record
df["Revenue"] = df["Quantity"] * df["Price"]

# Calculate total revenue
total = df["Revenue"].sum()

# Calculate product-wise revenue
products = df.groupby("Product", sort=True)["Revenue"].sum()

top_product = products.idxmax()

# Calculate category-wise revenue
categories = df.groupby("Category", sort=True)["Revenue"].sum()

# Display results
print(f"Total Revenue: {total:.2f}")
print(f"Top Product: {top_product} {products[top_product]:.2f}")

print("Category-wise Revenue:")

for category, revenue in categories.items():
    print(f"{category}: {revenue:.2f}")

# Save category summary
categories.to_csv(
    folder / "category_report.csv",
    float_format="%.2f"
)

# Create category revenue chart
plt.figure(figsize=(8, 5))

sns.barplot(x=categories.index, y=categories.values)

plt.title("Category-wise Sales Revenue")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.tight_layout()

plt.savefig(folder / "category_sales.png")
plt.close()
