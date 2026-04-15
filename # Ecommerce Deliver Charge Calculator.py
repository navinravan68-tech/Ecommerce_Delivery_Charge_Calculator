# Ecommerce Delivery Charge Calculator

Amount = float(input("Enter your order amount:"))
if Amount > 1000:
    delivery = 0
elif Amount > 500:
    delivery = 50
else:
    delivery = 100
total = delivery + Amount
print("Delivery charge:",delivery)
print("Total amount:",total)
