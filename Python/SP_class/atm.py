acc=int(input("Enter account balance"))
withdraw=int(input("Enter the amount"))
balance=acc-withdraw
flag=0
if(balance>500):
    flag=1
if(withdraw%100==0):
    flag=1
if(flag==1):
    print("Transaction is success","balance is",balance,sep="\n")    
if(flag==0):
    print("Failure")