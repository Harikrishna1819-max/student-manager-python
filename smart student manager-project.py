students = []

while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        name = input("Enter name: ")
        m1 = int(input("Mark 1: "))
        m2 = int(input("Mark 2: "))
        m3 = int(input("Mark 3: "))

        total = m1 + m2 + m3
        avg = total / 3

        if avg >= 50:
            result = "Pass"
        else:
            result = "Fail"

        student = {
            "name": name,
            "total": total,
            "average": avg,
            "result": result
        }

        students.append(student)
        print("Student added successfully!")

    elif choice == 2:
        for s in students:
            print("\nName:", s["name"])
            print("Total:", s["total"])
            print("Average:", s["average"])
            print("Result:", s["result"])

    elif choice == 3:
        break

    else:
        print("Invalid choice")
