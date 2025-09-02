#list of supermarket items and prices 
items = [
       
        {"name": "Matooke", "price": 12000},
        {"name": "Rice", "price": 4500},
        {"name": "oranges", "price": 6000},
        {"name": "Cassava", "price": 12000}
    ]

total = 0
print ("-------Super market Items-------------")
for item in items:
    print(f"{item['name']} - UGX: {item['price']}")
    total += item['price']

print("")    
print("-----Total price  of the items")
print(f"Total: UGX: {total}")
    

