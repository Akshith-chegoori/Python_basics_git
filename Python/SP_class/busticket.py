dist=int(input("Enter the distance"))
age=int(input("Enter the age"))
price=dist*5
if(age<12):
    price=(0.5)*price
elif(age>=60):
    price=(0.7)*price
print("ticket cost is",price,sep="=")    