# # # # # scope 

# enemies = 1 
# def increase_enemies():
#     enemies = 2
#     print(f"enemies inside function: {enemies}")
# increase_enemies()
# print(f"enemies outside functions: {enemies}")

# # local scope
# def drink_portion():
#     portion_strength = 2
#     print(portion_strength)
    
# drink_portion()
# print(portion_strength)    

# global scope
# player_health = 10

# def game():
#     def drink_potion():
#         potion_streangth = 2
#         print(player_health)
        
#     drink_potion()
# print(player_health)


# game_leval = 3  
# # def create-game():
# enemies = ["skeleton", "zombies", "aliens" ]
# if game_leval < 5:
#         new_enemy = enemies[2]
        
# print (new_enemy)



#  chosing a random number
from random import randint

EASY_LEVEL_TURNS = 10
HARD_LEVEL_TURNS = 5

# function to check user's guess against actual answer
def check_answer(guess, answer, turns):
    """Checks guess against answer. Returns (turns_remaining, is_correct)."""
    if guess > answer:
        print("Too high.")
        return turns - 1, False
    elif guess < answer:
        print("Too low.")
        return turns - 1, False
    else:
        print(f"You got it! The answer was {answer}.")
        return turns, True

# function to set difficulty.
def set_difficulty():
    """Ask the user to choose a difficulty and return number of turns."""
    while True:
        level = input("Choose a difficulty. Type 'easy' or 'hard': ").lower()
        if level == "easy":
            return EASY_LEVEL_TURNS
        elif level == "hard":
            return HARD_LEVEL_TURNS
        else:
            print("Invalid choice. Please type 'easy' or 'hard'.")

def game():
    print("Welcome to the Number Guessing Game! 🎯")
    print("I'm thinking of a number between 1 and 100.")
    answer = randint(1, 100)
    print(f"the correct answer is {answer}")
    
    turns = set_difficulty()
    print(f"You have {turns} attempts remaining to guess the number.")

    is_correct = False
    while turns > 0 and not is_correct:
        print(f"You have {turns} attempts remaining to guess the number.")
        try:
            guess = int(input("Make a guess: "))
        except ValueError:
            print("Please enter a valid integer.")
            continue

        turns, is_correct = check_answer(guess, answer, turns)

        if is_correct:
            return
        if turns == 0:
            print("You've run out of guesses. You lose.")
            return
        else:
            print("Guess again.")

# Track the number of turns and reduce by 1 if they get it wrong

if __name__ == "__main__":
    game()

# Track the number of turns and reduce by 1 if they get it wrong

game()

    
            













