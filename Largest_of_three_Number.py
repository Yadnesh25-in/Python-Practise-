num1 = int(input("Enter 1st Number: "))
num2 = int(input("Enter 2nd Number: "))
num3 = int(input("Enter 3rd Number: "))

if(num1>num2) and (num1>num3):
    print(f'Num1 in largest')
elif(num2>num1) and (num2>num3):
    print("num2 is largest")
else:
    print("num3 is largest")        
