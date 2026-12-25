import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv("sales.csv")

df['Revenue']=df['Quantity']*df['Price']
print(df)

# bar chart - category wise revenue
# cat_revenue=df.groupby('Category')['Revenue'].sum()
# print(sum)
# # visualization
# cat_revenue.plot(kind="bar",color="skyblue",edgecolor="black")
# plt.title('Category wise revenue')
# plt.xlabel('Category')
# plt.ylabel('Revenue')
# plt.xticks(rotation=30)
# plt.show()

# pie chart - category wise quantity sold

cat_qty = df.groupby("Category")["Quantity"].sum()
plt.pie(
    cat_qty,
    labels =cat_qty.index,
    autopct = "%1.2f%%",
    startangle = 90    
)
plt.title("category wise quantity sold")
plt.show()

# histogram
# plt.hist(df['Price'],bins=6,color="orange",edgecolor="green")
# plt.title("distribution of product price")
# plt.xlabel("product price")
# plt.ylabel("No. of products")
# plt.show()

# scatter plot - quantity vs revenue
# plt.scatter(df["Quantity"],df["Revenue"],color="green",s=80)
# plt.title("Quauntity vs revenue")
# plt.xlabel("Quantity")
# plt.ylabel("Revenue")
# plt.grid(True)
# plt.show()

# # line plot - revenue by order
# plt.plot(df["OrderID"],df["Revenue"],color="orange",marker="*")
# plt.title("Revenue across orders")
# plt.xlabel("OrderID")
# plt.ylabel("Revenue")
# plt.grid(False)
# plt.show() 