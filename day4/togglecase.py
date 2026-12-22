a=input("enter the string:")
result=""
for i in a:
    if i.isupper():
        result+=i.lower()
    elif  i.islower():
        result+=i.upper()
print("Togglecase of string:",result)