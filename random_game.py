import random
print("Enter the range")
small=int(input("Enter the smallest number "))
large=int(input("Enter the largest number "))
number1=(random.randint(small,large))
attempt=int(input("Enter the number of attempts "))
attempts=0
for i in range(1,attempt+1,1):
    number2=int(input("Guess the the number between the range "))
    if number2>number1:
        print("THINK LOWER")
        attempts+=1
    elif number2<number1:
        print("THINK HIGHER")
        attempts+=1
    else:
        attempts+=1
        print("YOU GUESSED RIGHT")
        print("YOU GUESSED IT IN  "+ str(attempts) + " ATTEMPTS.")
        break
else:
       print("Sorry you ran out of attempts.The number was " + str(number1))