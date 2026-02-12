def even(arg1):
    if (arg1%2==0):
        return True
    else:
        return False
a=int(input("Enter a number:"))
if (even(a)):
    print("Even")
else:
    print("Not even")