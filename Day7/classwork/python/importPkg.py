# from pkg import fun
# from pkg import fun1

# fun()
# fun1()

from pkg2.mymath1 import sum

num1 = int(input("Enter num1 = "))
num2 = int(input("Enter num2 = "))

add = sum(num1,num2)

print(f"Addition = {add}")