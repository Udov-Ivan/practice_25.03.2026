USD_UAH = 43.83

price = [10, 14, 90, 123, 67, 3, 9.5]

new_price = [p*USD_UAH*1.1 if p*USD_UAH > 3000 else p*USD_UAH for p in price ]
print(new_price)