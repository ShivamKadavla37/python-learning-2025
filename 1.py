import json
import os

DATA_FILE = "students.json"

def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as file:
        return json.load(file)

def save_data(data):
    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)

def add_student():
    students = load_data()
    roll_no = input("Enter Roll No: ")
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    course = input("Enter Course: ")
    marks = float(input("Enter Marks: "))
    for s in students:
        if s["roll_no"] == roll_no:
            print("Student with this Roll Number already exists!")
            return
    students.append({"roll_no": roll_no, "name": name, "age": age, "course": course, "marks": marks})
    save_data(students)
    print("Student added successfully!")

def view_all_students():
    students = load_data()
    if not students:
        print("No students found.")
        return
    print("\n--- All Students ---")
    print("{:<10} {:<20} {:<5} {:<10} {:<10}".format("RollNo", "Name", "Age", "Course", "Marks"))
    print("-" * 60)
    for s in students:
        print("{:<10} {:<20} {:<5} {:<10} {:<10}".format(s["roll_no"], s["name"], s["age"], s["course"], s["marks"]))

def search_student():
    students = load_data()
    roll_no = input("Enter Roll No to search: ")
    for s in students:
        if s["roll_no"] == roll_no:
            print("\n--- Student Found ---")
            print("RollNo :", s["roll_no"])
            print("Name   :", s["name"])
            print("Age    :", s["age"])
            print("Course :", s["course"])
            print("Marks  :", s["marks"])
            return
    print("No student found with that roll number.")

def update_student():
    students = load_data()
    roll_no = input("Enter Roll No of student to update: ")
    for s in students:
        if s["roll_no"] == roll_no:
            new_name = input(f"New Name ({s['name']}): ") or s['name']
            new_age = input(f"New Age ({s['age']}): ")
            new_course = input(f"New Course ({s['course']}): ") or s['course']
            new_marks = input(f"New Marks ({s['marks']}): ")
            s['name'] = new_name
            s['age'] = int(new_age) if new_age else s['age']
            s['course'] = new_course
            s['marks'] = float(new_marks) if new_marks else s['marks']
            save_data(students)
            print("Student updated successfully!")
            return
    print("No student found with that roll number.")

def delete_student():
    students = load_data()
    roll_no = input("Enter Roll No of student to delete: ")
    for s in students:
        if s["roll_no"] == roll_no:
            confirm = input("Are you sure (y/n)? ")
            if confirm.lower() == "y":
                students.remove(s)
                save_data(students)
                print("Student deleted successfully!")
            else:
                print("Deletion cancelled.")
            return
    print("No student found with that roll number.")

def main():
    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")
        choice = input("Enter your choice (1-6): ")
        if choice == '1':
            add_student()
        elif choice == '2':
            view_all_students()
        elif choice == '3':
            search_student()
        elif choice == '4':
            update_student()
        elif choice == '5':
            delete_student()
        elif choice == '6':
            print("Exiting... Bye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
