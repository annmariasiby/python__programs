number1=int(input("Enter a positive number"))
even=0
odd=0
while number1 > 0:
    digit=number1 % 10
    number1//=10
    if digit %2==0:
        even+=1
    else:
        odd+=1
print("even digits",even)
print("odd digits",odd)