import pandas as pd

# 方法一：用字典建立
data_dict = {
    "Product": ["Apple", "Banana", "Orange", "Mango", "Grape", "Guava"],
    "Price": [30, 20, 25, 60, 45, 35],
    "Sales": [100, 150, 80, 60, 90, 54]
}
df1 = pd.DataFrame(data_dict)

# 方法二：用列表（子列表）建立
data_list = [
    ["Apple", 30, 100],
    ["Banana", 20, 150],
    ["Orange", 25, 80],
    ["Mango", 60, 60],
    ["Grape", 45, 90],
    ["Guava", 35, 54]
]
df2 = pd.DataFrame(data_list, columns=["Product", "Price", "Sales"])

# 前 5 筆、後 5 筆
print(df1.head())
print(df1.tail())

# 數值欄位統計，四捨五入到小數點後 2 位
stats = df1.describe().round(2)
print(stats)

# 存檔
stats.to_csv("0520_stock2.csv")