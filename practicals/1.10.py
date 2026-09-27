# =====================================================
# AI SMART ATTENDANCE SYSTEM
# Face Recognition Simulation
# AI Semester 5 Practical
# =====================================================

# Import Libraries
import time
import datetime

# Display Title
print("=" * 65)
print("       AI SMART ATTENDANCE SYSTEM")
print("=" * 65)

# Registered Students
students = [
    "Rahul",
    "Priya",
    "Amit",
    "Neha",
    "Karan"
]

print("\nRegistered Students")

for student in students:
    print("-", student)

print("\nCamera is Ready...")
time.sleep(2)

print("AI is Scanning Face...")
time.sleep(2)

# Face Recognition Simulation
name = input("\nEnter Detected Face Name : ")

# Current Date and Time
current_time = datetime.datetime.now()

# Attendance Decision
if name in students:

    print("\nFace Matched Successfully")
    print("Attendance Marked")

    print("\nAttendance Details")
    print("-------------------------")
    print("Student Name :", name)
    print("Date :", current_time.strftime("%d-%m-%Y"))
    print("Time :", current_time.strftime("%H:%M:%S"))
    print("Status : Present")

else:

    print("\nUnknown Face Detected")
    print("Attendance Not Marked")

print("\nSystem Closed Successfully")
