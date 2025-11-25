import random
from art import logo

print(logo)
print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100.")



def play_game():

    randomNumber = random.randint(1, 100)
    difficulty = input("Choose difficulty. Type 'easy' or 'hard':")
    if difficulty == "easy":
        number_of_lives = 10
        while number_of_lives > 0:
            guess = int(input(f"You have {number_of_lives} attempts remaining to guess the number. Make a guess:"))
            if guess > randomNumber:
                number_of_lives -= 1
                print("You guessed too high.")
            elif guess < randomNumber:
                number_of_lives -= 1
                print("You guessed too low.")
            elif guess == randomNumber:
                print("Good job! You guessed the number.")
                break

    elif difficulty == "hard":
        number_of_lives = 5
        while number_of_lives > 0:
            guess = int(input(f"You have {number_of_lives} attempts remaining to guess the number. Make a guess: "))
            if guess > randomNumber:
                number_of_lives -= 1
                print("You guessed too high.")
            elif guess < randomNumber:
                number_of_lives -= 1
                print("You guessed too low.")
            elif guess == randomNumber:
                print("Good job! You guessed the number.")
                break
    else:
        print("Sorry, you didn't choose 'easy' or 'hard'")
    print("The number was " + str(randomNumber))


play_game()