print("========================================================================================")
print("================================CALCULATOR==============================================")
print("========================================================================================")

print("Choose any of below opeartor to caluclate your numbers")
print("1=addition")
print("2=substraction")
print("3=multiplication")
print("4=division")

opstion=int(input("Enter operator option:"))
if(opstion in[1,2,3,4]):
    print(" ")
else:
    print("You entered invalid operators")

num1=int(input("Enter your 1st number:"))
num2=int(input("Enter your 2nd number:"))

if(opstion==1):
    result=num1+num2
elif(opstion==2):
    result=num1-num2
elif(opstion==3):
    result=num1*num2
elif(opstion==4):
    result=num1/num2
else:
    print("this is not avaiable in my calsi")

print("your result of operator is=",format(result))






