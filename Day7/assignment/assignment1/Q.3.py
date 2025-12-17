marks = int(input("Enter the marks:"))

if marks >= 75 :
    print("Grade : Distinction")
elif marks >= 60 & marks < 75 :
    print("Grade : First Class")
elif marks >= 50 & marks < 60 :
    print("Grade : Second Class")
elif marks >= 35 & marks < 50 :
    print("Grade : Pass")
else: 
    print("Grade :Fail")