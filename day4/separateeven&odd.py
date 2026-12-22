a=list(map(int,input("Enter the numbers:").split()))
even_arr=[]
odd_arr=[]
for i in a:
    if  i%2==0:
        even_arr.append(i)
    else:
        odd_arr.append(i)
print("Even numbers:",even_arr)
print("Odd numbers:",odd_arr)