a=int(input("enter number of units consumed "))
if(a<=100):
    price=a*1
elif(a>100 and a<=200):
    price=a*2
elif(a>200):
    price=a*5
if(price>500):
    price=(1.1)*price   
print("Bill is",price,sep="=")          