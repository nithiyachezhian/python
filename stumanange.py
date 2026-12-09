student=[]
while True:
    print("1.Add student")
    print("2.View student")
    print("3.Update student")
    print("4.Delete student")
    print("5.Exit")
    choice=int(input("Enter choice:"))
    if choice==1:
        name=input("Enter name:")
        student.append(name)
        print("Student added")
    elif choice==2:
        print("Student List:")
        for student in student:
            print(student)
    elif choice==3:
        old_name=input("Enter student name to update:")
        if old_name in students:
            new_name=input("Enter new name:")
            index=students.index(old_name)
            student[index]=new_name
            print("Student updated student")
        else:
            print("Student not found")
    elif choice==4:
        name=input("Enter student name& delete:")
        if name in student:
            student.remove(name)
            print("Student deleted")
        else:
            print("Student not found")
    elif choice==5:
        print("Thank you")
        break
    else:
        print("Invalid choice")



