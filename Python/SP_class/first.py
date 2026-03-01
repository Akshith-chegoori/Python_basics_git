n=int(input())
z=[]
p=[]
for i in range(0,n):
    z=z+[str(input())]
z=sorted(z)  
for name in z:
    p=p+[name[0]]
print(p) 