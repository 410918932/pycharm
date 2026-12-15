import pandas as pd

stock1 = pd.Series([120, 80, None, 60, 95, None, 110])
print("stock1")
print(stock1)
print("")

stock2 = pd.Series([120, 80, None, 60, 95, None, 110],
                   index=["Apple", "Banana", "Orange", "Mango", "Grape", "Peach", "Melon"])
print("stock2")
print(stock2)
print("")

stock3 = stock2.to_dict()
print("stock3")
print(stock3)
print("")

print(f"Banana 庫存： {stock3.get('Banana')}")
print("")

# 存檔要用 stock2（Series），字典不能 to_csv
stock2.to_csv("0520_stock1.csv")

print("缺失值檢查：")
print(stock2.isnull())