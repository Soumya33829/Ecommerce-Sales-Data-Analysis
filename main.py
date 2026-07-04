import os

# Create output folder if it doesn't exist
os.makedirs("output", exist_ok=True)

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")

df = pd.read_csv("data/Online Retail.csv")

df.dropna(inplace=True)

df = df[df["Quantity"]>0]

df = df[df["UnitPrice"]>0]

df["Revenue"] = df["Quantity"]*df["UnitPrice"]

df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

df["Month"] = df["InvoiceDate"].dt.to_period("M")

country = df.groupby("Country")["Revenue"].sum().sort_values(ascending=False)

products = df.groupby("Description")["Revenue"].sum().sort_values(ascending=False)

monthly = df.groupby("Month")["Revenue"].sum()

customers = df.groupby("CustomerID")["Revenue"].sum().sort_values(ascending=False)

country.head(10).plot(kind="bar", figsize=(10,5))
plt.title("Country Revenue")
plt.tight_layout()
plt.savefig("output/country_sales.png")
plt.close()

monthly.plot(figsize=(10,5))
plt.title("Monthly Revenue")
plt.tight_layout()
plt.savefig("output/monthly_sales.png")
plt.close()

products.head(10).plot(kind="bar", figsize=(10,5))
plt.title("Top Products")
plt.tight_layout()
plt.savefig("output/top_products.png")
plt.close()

country.head(5).plot(kind="pie",autopct="%1.1f%%")
plt.ylabel("")
plt.tight_layout()
plt.savefig("output/pie_country.png")
plt.close()

df.to_csv("output/cleaned_data.csv",index=False)

print("Analysis Completed Successfully")