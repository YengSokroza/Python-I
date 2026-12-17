
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Sales data
data = {
    "Product": ["Laptop", "Mouse", "Keyboard", "Monitor", "Headphones"],
    "Quantity": [5, 20, 10, 8, 15],
    "Price": [800, 15, 30, 150, 40]
}

# Create DataFrame
df = pd.DataFrame(data)

# Calculate total revenue for each product
df["Revenue"] = df["Quantity"] * df["Price"]

# Calculate total and average revenue
total_sales = np.sum(df["Revenue"])
average_sales = np.mean(df["Revenue"])

# Display sales report
print("===== SALES REPORT =====")
print(df)

print("\nTotal Revenue: $", total_sales)
print("Average Revenue: $", average_sales)

# Create sales chart
plt.bar(df["Product"], df["Revenue"])
plt.title("Sales Revenue by Product")
plt.xlabel("Product")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()
