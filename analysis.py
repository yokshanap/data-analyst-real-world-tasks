import pandas as pd
df=pd.read_csv("sales.csv")
print(df.head())
print(df.shape)
print(df.columns)
print(df.info())
print(df.isnull().sum())
print(df.duplicated().sum())
df["date"] = pd.to_datetime(df["date"])

df["month"] = df["date"].dt.month

monthly_sales = df.groupby("month")["sales"].sum()

print(monthly_sales)
print(df)
sales_decrease=monthly_sales[10]-monthly_sales[11]
print(sales_decrease)
percentage_decrease=(monthly_sales[10]-monthly_sales[11])/monthly_sales[10]*100
print(percentage_decrease)
print(round(percentage_decrease, 2))
city_sales=df.groupby(["city","month"])["sales"].sum()
print(city_sales)
category_sales=df.pivot_table(index="category",
                              columns="month",
                              values="sales",
                              aggfunc="sum"
                              )
category_sales["decreases"]=(
    category_sales[10]-category_sales[11]
)
print(category_sales)
qlty_ana=df.pivot_table(
    index="category",
    columns="month",
    values="quantity",
    aggfunc="sum"
)
print(qlty_ana)
df["price_per_unity"]=df["sales"]/df["quantity"]
price_ana=df.pivot_table(
    index="category",
    columns="month",
    values="price_per_unity",
    aggfunc="mean"
)
print(price_ana)