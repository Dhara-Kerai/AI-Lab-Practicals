# ==========================================
# AI Product Quality Inspection System
# AI Semester 5 Practical
# Developed Using Python
# ==========================================

# Import time library
# It is used to create delay in the program
import time

# Display Program Title
print("=" * 50)
print("AI PRODUCT QUALITY INSPECTION")
print("=" * 50)

# Take Product Name from User
product_name = input("Enter Product Name : ")
# Camera Simulation
print("\nCamera is capturing product image...")
time.sleep(2) # Wait for 2 seconds

# AI Analysis Simulation
print("AI is analyzing product quality...")
time.sleep(3) # Wait for 3 seconds
# User enters AI result
# (In real AI systems this result comes from Machine Learning)
quality = input("\nEnter AI Result (Good / Defective): ")
# Convert input into lowercase
quality = quality.lower()
# Decision Making
if quality == "good":
    print("\n------------------------------")
    print("Inspection Result")
    print("------------------------------")
    print("Product Name :", product_name)
    print("Quality : GOOD")
    print("Status : Passed")

    print("Next Step : Packaging Department")

else:

    print("\n------------------------------")
    print("Inspection Result")
    print("------------------------------")

    print("Product Name :", product_name)
    print("Quality : DEFECTIVE")
    print("Status : Failed")
    print("Next Step : Reject Product")

    print("\nInspection Completed Successfully.")
    print("=" * 50)