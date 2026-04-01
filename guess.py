import random
print("Welcome to the number guessing game.We have a number that needs to be guessed.You have 10 attempts.")
print("The secret number is in between 1 and 50")
secret_number=random.randint(1,50)
attempts=5
is_guess_correct=False
num=1
while num<=5:
    print(f"You have {attempts} attempts left!")
    user_number=int(input("Enter your guess:"))
    if user_number==secret_number:
        print("Congrats.Your guess is correct!")
        is_guess_correct=True
        break
    else:
        print("Your guess is wrong!")
        if user_number<secret_number:
            print("Try higher.")
        else:
            print("Try lower.")
    num+=1
    attempts-=1
    
if not is_guess_correct:
    print("Bad luck you could'nt guess the number in given  attempts.")
print(f"The secret number was {secret_number}.Game Over!!!")
