products = ["Laptop", "Phone", "Tablet", "Monitor", "Keyboard"]
cost_prices = [900, 600, 300, 200, 50]
selling_prices = [1200, 800, 450, 300, 100]
units_sold = [3, 7, 5, 2, 10]
low_stock_threshold = 4

calculate_profit=list(zip(products, cost_prices, selling_prices, units_sold))
for product, cost_price, selling_price, units in calculate_profit:
   profit_per_unit = selling_price - cost_price
   total_profit = profit_per_unit * units
   print(f"Product: {product}, Total Profit: ${total_profit}")
high_performing_products =[ product for product, cost_price, selling_price, units in calculate_profit if (selling_price - cost_price) * units >= 1000]
print(f'High Performing Products: {high_performing_products}')
high_sales_products= sorted(calculate_profit, key=lambda x: (x[2]-x[1])*x[3], reverse=True)
print(f'Products sorted by total profit: {[product for product, _, _, _ in high_sales_products]}')
sales_ranking =enumerate(high_sales_products, start=1)
for rank, (product, cost_price, selling_price, units) in sales_ranking:
    print(f"Rank {rank}: {product} with total profit ${(selling_price - cost_price) * units}")
index =0
low_stock_products=0
while index < len(units_sold):
    if units_sold[index] < low_stock_threshold:
        low_stock_products += 1
    index += 1

print(f"Low Stock Products: {low_stock_products}")

total_store_profit = sum((selling_price - cost_price) * units for product, cost_price, selling_price, units in calculate_profit)
print(f"Total Store Profit: ${total_store_profit}")

for product, cost_price, selling_price, units in calculate_profit:
    profit_per_unit = selling_price - cost_price
    profit_margin = (profit_per_unit / selling_price * 100) if selling_price > 0 else 0
    print(f"Product: {product}, Profit Margin: {profit_margin:.2f}%")