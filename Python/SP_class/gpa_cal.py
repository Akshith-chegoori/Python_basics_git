m=int(input("Enter maths gpa"))
pps=int(input("Enter pps gpa"))
ppsl=int(input("Enter pps lab gpa"))
che=int(input("Enter chem gpa"))
chel=int(input("Enter chem lab gpa"))
eng=int(input("Enter english gpa"))
engl=int(input("Enter english lab gpa"))
work=int(input("Enter workshop gpa"))
m=m*4
pps=pps*3
che=che*4
eng=eng*2
work=work*3
ppsl=ppsl*1.5
chel=chel*1.5
sum1=m+pps+eng+work+ppsl+chel+engl
sum1=sum1/16
print("your sgpa is",sum1,sep="=")