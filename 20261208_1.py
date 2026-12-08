# -*- coding: utf-8 -*-
"""
Grocery Inventory and Sales Dataset 作業（不用 pandas，只用 Python 內建模組）
1. 計算每個商品的總庫存價值
2. 找出最暢銷的商品
3. 計算打 9 折後的收入

使用方式：把從 Kaggle 下載的 CSV 跟這支程式放在同一個資料夾，然後執行
    python grocery_analysis_no_pandas.py
"""
import csv
import os

here = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(here, "Grocery_Inventory_and_Sales_Dataset.csv")

# 用字典記錄每個商品的加總結果
inventory_value = {}  # 商品名稱 -> 總庫存價值
sales_volume = {}     # 商品名稱 -> 總銷售量
revenue = {}          # 商品名稱 -> 原始收入

# ---------- 讀取資料並逐筆計算 ----------
with open(csv_path, newline="", encoding="utf-8-sig") as f:
    reader = csv.DictReader(f)
    for row in reader:
        name = row["Product_Name"]
        stock = int(row["Stock_Quantity"])
        sales = int(row["Sales_Volume"])
        # Unit_Price 原本是 "$4.50 " 這種文字，要先去掉 $ 和空白才能轉成數字
        price = float(row["Unit_Price"].replace("$", "").replace(",", "").strip())

        # 同一個商品名稱會有好幾筆，所以用 get(name, 0) 累加起來
        inventory_value[name] = inventory_value.get(name, 0) + stock * price
        sales_volume[name] = sales_volume.get(name, 0) + sales
        revenue[name] = revenue.get(name, 0) + sales * price

# ---------- 1. 每個商品的總庫存價值 ----------
print("=== 1. 每個商品的總庫存價值（前 10 名）===")
ranked = sorted(inventory_value.items(), key=lambda x: x[1], reverse=True)
for name, value in ranked[:10]:
    print(f"{name:<20} ${value:>12,.2f}")
print(f"全部商品庫存總價值：${sum(inventory_value.values()):,.2f}\n")

# ---------- 2. 最暢銷的商品 ----------
best_name = max(sales_volume, key=sales_volume.get)
print("=== 2. 最暢銷商品 ===")
print(f"最暢銷：{best_name}，總銷售量 {sales_volume[best_name]}")
print("銷售量前 5 名：")
for name, sales in sorted(sales_volume.items(), key=lambda x: x[1], reverse=True)[:5]:
    print(f"{name:<20} {sales:>6}")
print()

# ---------- 3. 打 9 折後的收入 ----------
# 9 折收入 = 原始收入 × 0.9
discounted = {name: value * 0.9 for name, value in revenue.items()}

print("=== 3. 打 9 折後的收入（前 10 名）===")
print(f"{'商品':<20} {'原始收入':>12} {'9折後收入':>12}")
for name, value in sorted(discounted.items(), key=lambda x: x[1], reverse=True)[:10]:
    print(f"{name:<20} ${revenue[name]:>11,.2f} ${value:>11,.2f}")
print(f"原始總收入：${sum(revenue.values()):,.2f}")
print(f"9 折後總收入：${sum(discounted.values()):,.2f}")

# ---------- 存檔（Excel 可以直接開） ----------
out_path = os.path.join(here, "grocery_results.csv")
with open(out_path, "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)
    writer.writerow(["商品名稱", "總庫存價值", "總銷售量", "原始收入", "9折後收入"])
    for name in sorted(sales_volume, key=sales_volume.get, reverse=True):
        writer.writerow([
            name,
            round(inventory_value[name], 2),
            sales_volume[name],
            round(revenue[name], 2),
            round(discounted[name], 2),
        ])
print(f"\n結果已存到 {out_path}")