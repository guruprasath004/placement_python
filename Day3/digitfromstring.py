string1=input("Enter a string: ")
print(string1)
digits=""
for i in string1:
    if i.isdigit():
        digits=digits+i
print("Digits in the string are:", digits)