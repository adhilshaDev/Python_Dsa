a=input("Are you a regular customer(yes/no)")
price=int(input("Enter the amount of products:"))
discount=0
if price <= 2000:
    print("No discount")
elif price <= 5000:
    discount=(price*10)/100
elif price > 5000:
    discount=(price*20)/100
act_dis=price-discount
member_dis=act_dis-(act_dis*5)/100
print("Actual Price of product:",price)
print("Discount Price:",act_dis)
if a=="yes":
    print("Addictional discount as a member:",member_dis)
else:
    print("Thank You")

