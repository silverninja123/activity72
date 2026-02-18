#If a number is a multiple of 5 then print("multiple of 5) , if its a multiple of 10 then print("multiple of 10") else print its neither a multiple of 5 or 10

num=int(input("number :"))
if num%5==0:
    print("The number is multiplied by 5")
elif num%10==0:
    print("The number is a multiple of 10")
else:
    print("The number is not multiplied by 5 either 10")