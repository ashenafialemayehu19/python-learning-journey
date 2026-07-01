age=int(input("how old are you: "))
if age>=18:
    print("you are an adult.")
else:
    print("you are a minor.")


num=int(input("enter your number: "))
if num%2 == 0:
    print("num is even")
else:
    print("num is odd")


name=input("enter your name: ")
grade=int(input("enter your grade: "))
if grade>=90:
    print(f"{name} your grade is A+")
elif grade >=80:
    print(f"{name} your grade is A")
elif grade>=75:
    print(f"{name} your grade is B+")
elif grade >=68:
    print(f"{name} your grade is B")
elif grade>=60:
    print(f"{name} your grade is C+")
elif grade>=50:
    print(f"{name} your grade is C")
else:
    print(f"{name} you have failed!") 