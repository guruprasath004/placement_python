s=input("enter a string:")
a=""
for i in s:
    if i not in a:
        print(i,"=",s.count(i))
        a+=i
print(a)
