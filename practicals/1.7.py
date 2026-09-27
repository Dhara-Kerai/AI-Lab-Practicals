# ==========================================
# AI HOUSE PRICE PREDICTION SYSTEM
# AI Semester 5 Practical
# ==========================================

# Import Library
import time

# Display Title
print("=" * 60)
print("        AI HOUSE PRICE PREDICTION SYSTEM")
print("=" * 60)

# Input Details
owner = input("Enter Owner Name : ")

area = float(input("Enter House Area (Square Feet): "))
bedrooms = int(input("Enter Number of Bedrooms: "))
age = int(input("Enter House Age (Years): "))

print("\nAI is analyzing property details...")
time.sleep(2)

# ------------------------------------------------
# Simple Price Calculation Formula
#
# Base Price = Area × ₹5000
# Bedroom Bonus = Bedrooms × ₹2,00,000
# Age Deduction = Age × ₹10,000
# ------------------------------------------------

base_price = area * 5000

bedroom_price = bedrooms * 200000

age_deduction = age * 10000

estimated_price = base_price + bedroom_price - age_deduction

# Prevent Negative Price
if estimated_price < 0:
    estimated_price = 0

# Property Category
if estimated_price >= 10000000:
    category = "Luxury House"

elif estimated_price >= 5000000:
    category = "Premium House"

elif estimated_price >= 2500000:
    category = "Standard House"

else:
    category = "Budget House"

# Display Result
print("\n" + "=" * 60)
print("         HOUSE PRICE PREDICTION REPORT")
print("=" * 60)

print("Owner Name        :", owner)
print("Area              :", area, "Sq.ft")
print("Bedrooms          :", bedrooms)
print("House Age         :", age, "Years")
print("---------------------------------------------")
print("Estimated Price   : ₹", format(estimated_price, ",.2f"))
print("Property Category :", category)

print("\nPrediction Completed Successfully.")

