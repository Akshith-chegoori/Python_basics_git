sal=int(input("Enter the salary"))
ex=int(input("Enter the years of service"))
if(ex>10):
    sal=(1.2)*sal
elif(ex<=10 and ex>6):
    sal=(1.1)*sal    
elif(ex<6):
    sal=(1.05)*sal  
print("Final salary is",sal,sep="=")      