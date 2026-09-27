# ==========================================
# AI STUDENT RESULT PREDICTION SYSTEM
# AI Semester 5 Practical
# ==========================================

# Import required library
import time

# Display title
print("=" * 60)
print("      AI STUDENT RESULT PREDICTION SYSTEM")
print("=" * 60)

# Student Name
student_name = input("Enter Student Name : ")

# Enter Marks
print("\nEnter Marks (Out of 100)")

sub1 = float(input("Subject 1 : "))
sub2 = float(input("Subject 2 : "))
sub3 = float(input("Subject 3 : "))
sub4 = float(input("Subject 4 : "))
sub5 = float(input("Subject 5 : "))

# Calculate Total
total = sub1 + sub2 + sub3 + sub4 + sub5

# Calculate Percentage
percentage = total / 5

print("\nAI is analyzing student performance...")
time.sleep(2)

# Result Prediction
if percentage >= 80:
    grade = "A"
    result = "Excellent"
    suggestion = "Outstanding Performance. Keep it up!"

elif percentage >= 60:
    grade = "B"
    result = "Good"
    suggestion = "Good Job! Focus on weak subjects."

elif percentage >= 40:
    grade = "C"
    result = "Average"
    suggestion = "Need more practice and regular study."

else:
    grade = "F"
    result = "Fail"
    suggestion = "Work hard and improve your basics."

# Display Result
print("\n" + "=" * 50)
print("        STUDENT RESULT REPORT")
print("=" * 50)

print("Student Name :", student_name)
print("Total Marks  :", total, "/500")
print("Percentage   :", round(percentage, 2), "%")
print("Grade        :", grade)
print("Prediction   :", result)
print("Suggestion   :", suggestion)

print("\nPrediction Completed Successfully.")
