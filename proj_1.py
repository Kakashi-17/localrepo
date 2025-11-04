# import random

# target = random.randint(1, 100)

# while True:
#     userChoice = input("Guess the target or Quit(Q): ")
#     if(userChoice == "Q"):
#         break

#     userChoice = int(userChoice)
#     if(userChoice == target):
#         print("success : Correct Guess!!")
#         break
#     if(userChoice < target):
#         print("your number was too small. Take a bigger guess..")
#     else:
#         print("your number was too big. Take a smaller guess..")


# print("-----GAME OVER-----")

a = int(input("Enter your age : "))
print("your age is : ", a)

print(a>18)
print(a<=18)
print(a==18)
print(a!=18)
if(a>18):
    print("You can drive..")
else:
    print("you cannot drive")