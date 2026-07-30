import pandas as pd
customers = pd.read_csv("customers.CSV")
print(customers)
print("\nShape of the dataset:")
print(customers.shape)

print("\nColumn Names:")
print(customers.columns)

print("\nData Types:")
print(customers.dtypes)

transactions = pd.read_csv("Transactions.csv")
print(transactions)

merged_data = pd.merge(customers, transactions, on="customer_id")
print("\nMerged Dataset:")
print(merged_data)

payments = pd.read_csv("Payments.csv")
print("\nPayments Dataset:")
print(payments)

final_data = pd.merge(merged_data, payments, on="transaction_id")
print("\nFinal Merged Dataset:")
print(final_data)

print("\n===== BUSINESS ANALYSIS =====")
total_sales = final_data["amount"].sum()
print(f"Total Sales: ${total_sales:,.2f}")
print("Total Sales =", total_sales)

print("\nHighest Purchase")

highest_purchase = final_data["amount"].max()

print("Highest Purchase Amount = $", highest_purchase)

print("\nLowest Purchase")

lowest_purchase = final_data["amount"].min()

print("Lowest Purchase Amount = $", lowest_purchase)

print("\nAverage Purchase")

average_purchase = final_data["amount"].mean()

print("Average Purchase = $", round(average_purchase,2))
print("\nTotal Transactions")

total_transactions = final_data["transaction_id"].count()

print("Total Transactions =", total_transactions)

print("\n===== CUSTOMER TOTAL SPENDING =====")

customer_spending = final_data.groupby("customer_name")["amount"].sum()

print(customer_spending)
top_customer = customer_spending.idxmax()

print("\nHighest Spending Customer =", top_customer)

print("\n===== PAYMENT STATUS =====")

payment_status = final_data["payment_status"].value_counts()

print(payment_status)
print("\n===== PAYMENT METHODS =====")

payment_methods = final_data["payment_method"].value_counts()

print(payment_methods)

import matplotlib.pyplot as plt

payment_methods = final_data["payment_method"].value_counts()

plt.bar(payment_methods.index, payment_methods.values)

plt.title("Payment Method Usage")
plt.xlabel("Payment Method")
plt.ylabel("Count")

plt.show()
import matplotlib.pyplot as plt

payment_methods = final_data["payment_method"].value_counts()

plt.figure(figsize=(6,4))
plt.bar(payment_methods.index, payment_methods.values)

plt.title("Payment Method Usage")
plt.xlabel("Payment Method")
plt.ylabel("Count")

plt.tight_layout()
plt.show()
final_data.to_csv("final_report.csv", index=False)

print("\nReport Saved Successfully!")