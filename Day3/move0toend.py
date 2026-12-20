a=list(map(int,input("Enter the numbers:")))
b=[]
for i in a:
    if i!=0:
        b.append(i)
for i in a:
    if i==0:
        b.append(i)
print(b)

