name = input("Enter your name: ")

print(f"Hello, {name}!")
print("Welcome to this website!")

student = input("Are you a student? (yes / no) ")

if student == "yes":
    print("Student")

    print("--- STUDENT INFORMATION ---")

    student_name = input("Enter your student name: ")
    age = input("Enter your age: ")
    school = input("Enter your school: ")
    grade = input("Enter your grade level: ")
    section = input("Enter your section: ")
    average = float(input("Enter your average: "))

    if average >= 95:
        print("Excellent!")
    elif average >= 90:
        print("Very Good!")
    elif average >= 80:
        print("Good")
    elif average >= 75:
        print("Passed!")
    else:
        print("Failed!!!")

    print("--- STUDENT INFORMATION ---")

    print(f"Name: {student_name}")
    print(f"Age: {age}")
    print(f"School: {school}")
    print(f"Grade Level: {grade}")
    print(f"Section: {section}")
    print(f"Average: {average}")

else:
    print("Not a Student")


quiz = input("Do you want a simple Math quiz? (yes / no): ")

if quiz == "yes":
    print("Okay, get ready!")
    print("Let's start the multiplication quiz!")

    number = int(input("Enter a number: "))

    score = 0

    for i in range(1,11):
        print(f"\nQuestion {i}")

        answer = int(input(f"What is {number} x {i}? "))

        correct_answer = number * i

        if answer == correct_answer:
            print("Correct!")
            score = score + 1

        else:
            print("Wrong!")
            print(f"The correct answer is {correct_answer}")

    print(f"\n--- QUIZ RESULTS ---")
    print(f"Your score: {score}/10")

    if score == 10:
        print("Excellent!")
    elif score == 9:
        print("Very good!")
    elif score == 8:
        print("Good! You Passed!")
    else:
        print("You Failed! You should study more and practice")
    
else:
    print("Maybe next time!")

