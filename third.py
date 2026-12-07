import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Read number of records
n = int(input())

# Read labelled sales values
labels = []
sales = []

for i in range(n):
    label, value = input().split()
    labels.append(label)
    sales.append(float(value))

# Create Pandas DataFrame
df = pd.DataFrame({
    "Label": labels,
    "Sales": sales
})

# Calculate total sales
total_sales = df["Sales"].sum()

# Find highest sales (first occurrence in case of tie)
max_index = df["Sales"].idxmax()
highest_label = df.loc[max_index, "Label"]
highest_sales = df.loc[max_index, "Sales"]

# Matplotlib Line Chart
plt.figure(figsize=(8, 5))
plt.plot(df["Label"], df["Sales"], marker='o')

plt.title("Sales Visualization - Line Chart")
plt.xlabel("Label")
plt.ylabel("Sales")

plt.tight_layout()
plt.savefig("sales_line.png")
plt.close()

# Seaborn Bar Chart
plt.figure(figsize=(8, 5))
sns.barplot(x="Label", y="Sales", data=df, errorbar=None)

plt.title("Sales Visualization - Bar Chart")
plt.xlabel("Label")
plt.ylabel("Sales")

plt.tight_layout()
plt.savefig("sales_bar.png")
plt.close()

# Display results
print(f"Total Sales: {total_sales:.2f}")
print(f"Highest Sales: {highest_label} ({highest_sales:.2f})")
