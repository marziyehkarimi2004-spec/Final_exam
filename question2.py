try:

    with open("students.txt", "w", encoding="utf-8") as file:
        file.write("Ali\n")
        file.write("Sara\n")
        file.write("Nima\n")
        file.write("Maryam\n")


    with open("students.txt", "r", encoding="utf-8") as file:
        students = file.readlines()

    count = len(students)

    print("Student Names:")

    for name in students:
        print(name.strip())

    print("Number of students:", count)

except OSError:
    print("An error occurred while working with the file.")