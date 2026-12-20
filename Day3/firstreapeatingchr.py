a=input("enter the stirng:")
for i in a:
    if a.count(i)>1:
        print("reapeating character:")
        break
else:
    print("not reapeating character:")