a=list(map(int,input("Enter the firstnumbers:").split()))
b=list(map(int,input("Enter the secondnumbers:").split()))

c=sorted(a+b)
print("Merged sorted array:",set(c))
