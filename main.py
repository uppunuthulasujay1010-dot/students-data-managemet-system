from student import Student
import database

def menu():
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

def main():
    database.create_table()

    while True:
        menu()
        choice = input("Enter choice: ")

        try:
            if choice == "1":
                id = int(input("Enter ID: "))
                name = input("Enter Name: ")
                age = int(input("Enter Age: "))
                course = input("Enter Course: ")
                marks = float(input("Enter Marks: "))

                student = Student(id, name, age, course, marks)
                database.add_student(student)
                print("✅ Student added successfully!")

            elif choice == "2":
                students = database.view_students()
                for s in students:
                    print(s)

            elif choice == "3":
                id = int(input("Enter ID: "))
                student = database.search_student(id)
                print(student if student else "❌ Not found")

            elif choice == "4":
                id = int(input("Enter ID: "))
                name = input("Enter New Name: ")
                age = int(input("Enter New Age: "))
                course = input("Enter New Course: ")
                marks = float(input("Enter New Marks: "))

                student = Student(id, name, age, course, marks)
                database.update_student(student)
                print("✅ Updated successfully!")

            elif choice == "5":
                id = int(input("Enter ID: "))
                database.delete_student(id)
                print("✅ Deleted successfully!")

            elif choice == "6":
                print("Exiting...")
                break

            else:
                print("Invalid choice!")

        except Exception as e:
            print("❌ Error:", e)

if __name__ == "__main__":
    main()