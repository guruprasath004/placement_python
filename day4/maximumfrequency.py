a=input("Enter a string:")
max_count=0
max_char=""
for i in a:
    count=a.count(i)
    if count>max_count:
        max_count=count
        max_char=i
print("Maximum frequency character:",max_char)
print("Maximum frequency:",max_count)        