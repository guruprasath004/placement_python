str1=input("Enter first string: ")
words=str1.split()
shortest=words[0]
for word in words:
    if len(word)<len (shortest):
        shortest=word
print("Shortest word is:",shortest)
