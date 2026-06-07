import random
num= random.randrange(100)
for _ in range(1,11):
    temp= int(input("guess a number "))
    if num==temp:
        print("yor are guessing right number✅")
        break
    elif num>temp:
        print("you are guessing lower number")
    elif num<temp:
        print("you are guessing greater number")
else :
    print("Oops you are guessing wrong❌ ")
