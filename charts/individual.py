import os
import pandas as pd
import matplotlib.pyplot as plt

# Ensure charts folder exists
os.makedirs("charts", exist_ok=True)

# Sample sales data
data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May"],
    "Product_A": [200, 250, 300, 280, 350],
    "Product_B": [180, 220, 260, 240, 310],
    "Product_C": [150, 200, 230, 210, 260]
}
df = pd.DataFrame(data)

# 1. Product A trend
plt.plot(df["Month"], df["Product_A"], marker="o", color="blue")
plt.title("Product A Sales Trend")
plt.savefig("charts/Product_A_Trend.png")
plt.close()

# 2. May comparison
plt.bar(["A", "B", "C"], [df["Product_A"].iloc[-1],
                          df["Product_B"].iloc[-1],
                          df["Product_C"].iloc[-1]], color=["blue", "green", "orange"])
plt.title("May Sales Comparison")
plt.savefig("charts/May_Comparison.png")
plt.close()

# 3. Market share (May)
sales_may = [df["Product_A"].iloc[-1], df["Product_B"].iloc[-1], df["Product_C"].iloc[-1]]
plt.pie(sales_may, labels=["Product A", "Product B", "Product C"], autopct="%1.1f%%")
plt.title("Market Share (May)")
plt.savefig("charts/Market_Share_May.png")
plt.close()

# 4. All products trend
plt.plot(df["Month"], df["Product_A"], marker="o", label="Product A")
plt.plot(df["Month"], df["Product_B"], marker="s", label="Product B")
plt.plot(df["Month"], df["Product_C"], marker="^", label="Product C")
plt.title("Sales Trend by Product")
plt.legend()
plt.savefig("charts/All_Products_Trend.png")
plt.close()
