print("Sum of Even numbers")
a=int(input("Enter the Starting Number: "))
b=int(input("Enter the Ending Number: "))
sum=0
for i in range(a,b+1):
    if i % 2 ==0:
        sum=sum+i
print("Even numbers sum in given range: ",sum)