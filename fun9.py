def summation(low,high):
    for i in range (low,high+1):
        sum = sum + i
    return sum
#a=int(input("Enter the lower number"))
#b=int(input("Enter the higher number"))
print(summation(3,5))