import os
import pandas as pd
import matplotlib.pyplot as plt

# Create folder if it doesn't exist
os.makedirs("charts", exist_ok=True)

# Step 1: Create sample sales data
data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May"],
    "Product_A": [200, 250, 300, 280, 350],
    "Product_B": [180, 220, 260, 240, 310],
    "Product_C": [150, 200, 230, 210, 260]
}
df = pd.DataFrame(data)

# Step 2: Print summary statistics
print(df.describe())

# Step 3: Create subplots for dashboard
fig, axs = plt.subplots(2, 2, figsize=(10, 8))

# Line chart: Product A trend
axs[0, 0].plot(df["Month"], df["Product_A"], marker="o", color="blue")
axs[0, 0].set_title("Product A Sales Trend")

# Bar chart: Compare products in May
axs[0, 1].bar(["A", "B", "C"], [df["Product_A"].iloc[-1],
                                df["Product_B"].iloc[-1],
                                df["Product_C"].iloc[-1]], color=["blue", "green", "orange"])
axs[0, 1].set_title("May Sales Comparison")

# Pie chart: Market share in May
sales_may = [df["Product_A"].iloc[-1], df["Product_B"].iloc[-1], df["Product_C"].iloc[-1]]
axs[1, 0].pie(sales_may, labels=["Product A", "Product B", "Product C"], autopct="%1.1f%%")
axs[1, 0].set_title("Market Share (May)")

# Line chart: All products trend
axs[1, 1].plot(df["Month"], df["Product_A"], marker="o", label="Product A")
axs[1, 1].plot(df["Month"], df["Product_B"], marker="s", label="Product B")
axs[1, 1].plot(df["Month"], df["Product_C"], marker="^", label="Product C")
axs[1, 1].set_title("Sales Trend by Product")
axs[1, 1].legend()

# Step 4: Adjust layout, save, and show
plt.tight_layout()
fig.savefig("charts/sales_dashboard.png")   # save dashboard correctly
plt.show()

# Extra: Stacked bar chart saved separately
df.plot(x="Month", y=["Product_A", "Product_B", "Product_C"], kind="bar", stacked=True)
plt.title("Stacked Sales Contribution")
plt.savefig("charts/stacked_sales.png")
plt.show()
