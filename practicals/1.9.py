# ==========================================================
# AI LOAN APPROVAL PREDICTION SYSTEM
# AI Semester 5 Practical
# ==========================================================

# Import time library
import time

# Display Title
print("=" * 65)
print("          AI LOAN APPROVAL PREDICTION SYSTEM")
print("=" * 65)

# Applicant Details
name = input("Enter Applicant Name : ")

age = int(input("Enter Age : "))

income = float(input("Enter Monthly Income (₹): "))

credit_score = int(input("Enter Credit Score (300 - 900): "))

employment = input("Are you Employed? (Yes/No): ").lower()

print("\nAI is analyzing your application...")
time.sleep(2)

# Loan Decision
if age >= 21 and employment == "yes" and income >= 30000 and credit_score >= 700:

    status = "LOAN APPROVED"
    reason = "Applicant satisfies all eligibility criteria."

elif age >= 21 and employment == "yes" and income >= 20000 and credit_score >= 600:

    status = "LOAN APPROVED WITH CONDITIONS"
    reason = "Applicant may require additional document verification."

else:

    status = "LOAN REJECTED"
    reason = "Eligibility criteria not satisfied."

# Display Result
print("\n" + "=" * 60)
print("          LOAN APPROVAL REPORT")
print("=" * 60)

print("Applicant Name :", name)
print("Age            :", age)
print("Monthly Income : ₹", income)
print("Credit Score   :", credit_score)
print("Employment     :", employment.capitalize())

print("----------------------------------------------")
print("Loan Status    :", status)
print("Reason         :", reason)

print("\nPrediction Completed Successfully.")
