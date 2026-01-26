import random as rd

print("Enter 1 for Snake\nEnter 2 for Water\nEnter 3 for Gun")
print("Let's start the game!")
print("--" * 15)

while True:
    user_input = int(input("Enter your choice: "))
    user_input_2 = rd.randint(1, 3)
    if user_input == user_input_2:
        print("It's a tie!")

    elif user_input == 1 and user_input_2 == 2:
        print("You win! Snake drinks Water.")

    elif user_input == 1 and user_input_2 == 2:
        print("You lose! Gun shoots Snake.")

    elif user_input == 3 and user_input_2 == 1:
        print("You win! Gun shoots Snake.")

    elif user_input == 1 and user_input_2 == 3:
        print("You lose! Snake drinks Water.")

    elif user_input == 2 and user_input_2 == 3:
        print("You win! Water douses Gun.")
    
    elif user_input == 3 and user_input_2 == 2:
        print("You lose! Gun shoots Snake.")

    else:
        print("Invalid input! Please try again.")
    
     