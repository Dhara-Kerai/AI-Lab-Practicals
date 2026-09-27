# ==========================================================
# AI DISEASE PREDICTION SYSTEM
# AI Semester 5 Practical
# ==========================================================

# Import time library
import time

# Display Title
print("=" * 65)
print("          AI DISEASE PREDICTION SYSTEM")
print("=" * 65)

# Patient Name
patient = input("Enter Patient Name : ")

print("\nSelect Symptoms (Type Yes or No)\n")

# User Input
fever = input("Do you have Fever? : ").lower()
cough = input("Do you have Cough? : ").lower()
headache = input("Do you have Headache? : ").lower()
bodypain = input("Do you have Body Pain? : ").lower()
sorethroat = input("Do you have Sore Throat? : ").lower()

print("\nAI is analyzing symptoms...")
time.sleep(2)

# Disease Prediction
if fever == "yes" and cough == "yes" and sorethroat == "yes":
    disease = "Common Cold / Flu"
    advice = "Take proper rest, drink plenty of fluids, and consult a doctor."

elif fever == "yes" and headache == "yes" and bodypain == "yes":
    disease = "Viral Fever"
    advice = "Drink water, rest well, and seek medical advice."

elif cough == "yes" and sorethroat == "yes":
    disease = "Throat Infection"
    advice = "Avoid cold drinks and consult a healthcare professional."

elif headache == "yes":
    disease = "Migraine / Stress"
    advice = "Take adequate rest and consult a doctor if symptoms continue."

else:
    disease = "No Common Disease Detected"
    advice = "Maintain a healthy lifestyle and consult a doctor if symptoms worsen."

# Display Report
print("\n" + "=" * 60)
print("           DISEASE PREDICTION REPORT")
print("=" * 60)

print("Patient Name      :", patient)
print("Predicted Disease :", disease)
print("Health Advice     :", advice)

print("\nPrediction Completed Successfully.")
