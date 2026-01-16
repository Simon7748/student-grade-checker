student_name = input("Enter your name: ")
score = float(input("Enter your score: "))

if score >= 80:
    print("Excellent")
elif score >= 70:
    print("Good")
elif score >= 60:
    print("Fair")
elif score >= 50:
    print("Pass")
else:
    print("Fail")

print(student_name + "Your grade is: " + str(score))
