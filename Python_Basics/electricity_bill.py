a=int(input("Enter the units to calculate the bill"))
bill=0
if a<=100:
    bill=a*5
elif a<=200:
    bill=100*5+(a-100)*7
elif a>200:
    bill=100*5+100*7+(a-200)*10
print("Your Electricity Bill is:",bill)

       