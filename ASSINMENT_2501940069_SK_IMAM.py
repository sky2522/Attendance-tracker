# -------------------------------------------------------------
# Name: SK IMAM
# Date: 12-Nov-2025
# Roll no.: 2501940067
# Assignment Title: Attendance Tracker - Assignment 01
# Course: Programming for Problem Solving Using Python (ETCCPP171)
# -------------------------------------------------------------

from datetime import datetime

print("\n=== Student Attendance Tracker ===")
print("This program records attendance and can calculate absentees.\n")

attendance_data = {}

try:
    total_entries = int(input("How many students are present today? "))
    for i in range(total_entries):
        print(f"\nRecord {i + 1}")
        while True:
            student_name = input("Enter student name: ").strip()
            if student_name == "":
                print("Name cannot be blank. Try again.")
                continue
            if student_name in attendance_data:
                print("This name is already added! Please enter another.")
                continue
            break

        check_in = input("Enter time (e.g., 09:00 AM): ").strip()
        if check_in == "":
            check_in = datetime.now().strftime("%H:%M:%S")  # auto time if left blank

        attendance_data[student_name] = check_in

except ValueError:
    print("Invalid input! Please enter a valid number.\n")

print("\n" + "-" * 48)
print(f"{'Name':20s} | {'Check-in Time'}")
print("-" * 48)

for name, time in attendance_data.items():
    print(f"{name:20s} | {time}")

print("-" * 48)
print(f"Total Students Present: {len(attendance_data)}")

choice = input("\nDo you want to find absentees? (y/n): ").lower()
if choice == "y":
    try:
        total_students = int(input("Enter total number of students in class: "))
        absentees = total_students - len(attendance_data)
        if absentees < 0:
            absentees = 0
        print(f"Total Present: {len(attendance_data)}")
        print(f"Total Absent: {absentees}")
    except ValueError:
        print("Invalid input! Please enter a number.")

save = input("\nSave attendance report to a file? (y/n): ").lower()
if save == "y":
    filename = "attendance_record.txt"
    with open(filename, "w") as f:
        f.write("Student Attendance Report\n")
        f.write(f"Date: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}\n\n")
        f.write(f"{'Name':20s} | {'Check-in Time'}\n")
        f.write("-" * 45 + "\n")
        for name, time in attendance_data.items():
            f.write(f"{name:20s} | {time}\n")
        f.write("-" * 45 + "\n")
        f.write(f"Total Present: {len(attendance_data)}\n")
        if 'absentees' in locals():
            f.write(f"Total Absent: {absentees}\n")
    print(f"Report saved successfully as '{filename}'.")

print("\nHave a great day! Attendance recorded successfully.\n")
