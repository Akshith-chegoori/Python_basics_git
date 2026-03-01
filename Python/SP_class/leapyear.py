n=int(input("Enter a year"))
if(n%4==0):
    if(n%400==0 and n%100!=0):
        print("leap year")
    else:
        print("not a leap year")    
else:
    print("not a leap year")        