a=int(input("Enter 3 sides of a triangle"))
b=int(input())
c=int(input())
if(a==b and b==c and c==a):
    print("the triangle is eqilateral")
elif(a==b or b==c or a==c):
    if(a!=b or b!=c or a!=c):
       print("isoceles triangle")  
else:
    print("scalen")