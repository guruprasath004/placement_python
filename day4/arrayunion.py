a=list(map(int,input("Enter the number:").split()))
b=list(map(int,input("Enter the number:").split()))
c=set(a)|set(b)
print("Merged sorted array:",c)