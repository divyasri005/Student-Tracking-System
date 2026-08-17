import json
import os

FILE_NAME = "student.json"


# ================= LOAD DATA =================

def load_students():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except:
            return []
    return []


students = load_students()


# ================= SAVE DATA =================

def save_students():
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)


# ================= ADD STUDENT =================

def add_student():
    print("\n===== ADD STUDENT =====")

    roll = input("Enter Roll Number: ")

    # Check duplicate roll number
    for student in students:
        if student["roll"] == roll:
            print("Student with this Roll Number already exists!")
            return

    name = input("Enter Name: ")
    student_class = input("Enter Class: ")

    try:
        marks = float(input("Enter Marks: "))
        attendance = float(input("Enter Attendance %: "))
    except ValueError:
        print("Please enter numbers for Marks and Attendance.")
        return

    student = {
        "roll": roll,
        "name": name,
        "class": student_class,
        "marks": marks,
        "attendance": attendance
    }

    students.append(student)
    save_students()

    print("\nStudent Added Successfully!")
    print("Data Saved Successfully!")


# ================= DISPLAY STUDENTS =================

def display_students():
    print("\n===== ALL STUDENTS =====")

    if not students:
        print("No students found.")
        return

    for student in students:
        print("-----------------------------")
        print("Roll Number :", student["roll"])
        print("Name        :", student["name"])
        print("Class       :", student["class"])
        print("Marks       :", student["marks"])
        print("Attendance  :", student["attendance"], "%")


# ================= SEARCH STUDENT =================

def search_student():
    print("\n===== SEARCH STUDENT =====")

    roll = input("Enter Roll Number: ")

    for student in students:
        if student["roll"] == roll:
            print("\nStudent Found!")
            print("-----------------------------")
            print("Roll Number :", student["roll"])
            print("Name        :", student["name"])
            print("Class       :", student["class"])
            print("Marks       :", student["marks"])
            print("Attendance  :", student["attendance"], "%")
            return

    print("Student not found!")


# ================= UPDATE STUDENT =================

def update_student():
    print("\n===== UPDATE STUDENT =====")

    roll = input("Enter Roll Number: ")

    for student in students:
        if student["roll"] == roll:

            print("\nStudent Found!")

            student["name"] = input("Enter New Name: ")
            student["class"] = input("Enter New Class: ")

            try:
                student["marks"] = float(input("Enter New Marks: "))
                student["attendance"] = float(
                    input("Enter New Attendance %: ")
                )
            except ValueError:
                print("Please enter valid numbers.")
                return

            save_students()

            print("\nStudent Updated Successfully!")
            print("Data Saved Successfully!")
            return

    print("Student not found!")


# ================= DELETE STUDENT =================

def delete_student():
    print("\n===== DELETE STUDENT =====")

    roll = input("Enter Roll Number: ")

    for student in students:
        if student["roll"] == roll:

            students.remove(student)
            save_students()

            print("\nStudent Deleted Successfully!")
            print("Data Saved Successfully!")
            return

    print("Student not found!")


# ================= CHECK RESULT =================

def check_result():
    print("\n===== CHECK RESULT =====")

    roll = input("Enter Roll Number: ")

    for student in students:
        if student["roll"] == roll:

            marks = student["marks"]
            attendance = student["attendance"]

            print("\n===== RESULT =====")
            print("Name       :", student["name"])
            print("Roll Number:", student["roll"])
            print("Marks      :", marks)
            print("Attendance :", attendance, "%")

            # Result logic
            if marks >= 40 and attendance >= 75:
                print("Result     : PASS")

                if marks >= 90:
                    print("Grade      : A+")
                elif marks >= 80:
                    print("Grade      : A")
                elif marks >= 70:
                    print("Grade      : B")
                elif marks >= 60:
                    print("Grade      : C")
                else:
                    print("Grade      : D")

            else:
                print("Result     : FAIL")

                if marks < 40:
                    print("Reason     : Marks below 40")
                elif attendance < 75:
                    print("Reason     : Attendance below 75%")

            return

    print("Student not found!")


# ================= MAIN MENU =================

while True:

    print("\n================================")
    print("       STUDENT TRACKING SYSTEM")
    print("================================")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Check Result")
    print("7. Exit")
    print("================================")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        display_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        delete_student()

    elif choice == "6":
        check_result()

    elif choice == "7":
        print("\nThank you for using Student Tracking System!")
        break

    else:
        print("\nInvalid choice! Please select 1 to 7.")