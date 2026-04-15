# 🚚 E-commerce Delivery Charge Calculator

A simple Python-based mini project that calculates delivery charges based on order value, making it ideal for beginners building a Data Analyst / Python portfolio.

---

## 📌 Project Overview

This project simulates how e-commerce platforms calculate delivery fees based on purchase amount. It helps understand:

- Conditional logic in Python
- Real-world pricing strategies
- User input handling

---

## ⚙️ Features

✅ Calculates delivery charges based on order value  
✅ Applies discounts for higher purchase amounts  
✅ Beginner-friendly logic  
✅ Can be extended with more business rules  

---

## 🧠 Business Logic

| Order Value (₹) | Delivery Charge |
|----------------|----------------|
| Below 500      | ₹100        |
| 500 - 1000     | ₹50         |
| Above 1000     | Free Delivery  |

---

## 💻 Code

```python
# E-commerce Delivery Charge Calculator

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
