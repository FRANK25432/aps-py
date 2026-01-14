import random

# Deal a random card
def deal_card():
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    return random.choice(cards)

# Calculate the score from a list of cards
def calculate_score(cards):
    # Blackjack (Ace + 10)
    if sum(cards) == 21 and len(cards) == 2:
        return 0

    # Convert Ace from 11 to 1 if score is over 21
    while 11 in cards and sum(cards) > 21:
        cards.remove(11)
        cards.append(1)

    return sum(cards)

# Compare scores and decide winner
def compare(user_score, computer_score):
    if user_score == computer_score:
        return "Draw 😐"
    elif computer_score == 0:
        return "You lose 😭, opponent has Blackjack"
    elif user_score == 0:
        return "You win 😎 with a Blackjack"
    elif user_score > 21:
        return "You went over 😵, you lose"
    elif computer_score > 21:
        return "Opponent went over 😁, you win"
    elif user_score > computer_score:
        return "You win 🎉"
    else:
        return "You lose 😤"

# Main game logic
def play_game():
    user_cards = []
    computer_cards = []
    is_game_over = False

    # Initial deal (2 cards each)
    for _ in range(2):
        user_cards.append(deal_card())
        computer_cards.append(deal_card())

    # -------- USER TURN --------
    while not is_game_over:
        user_score = calculate_score(user_cards)
        computer_score = calculate_score(computer_cards)

        print(f"\nYour cards: {user_cards}, current score: {user_score}")
        print(f"Computer's first card: {computer_cards[0]}")

        # End conditions
        if user_score == 0 or computer_score == 0 or user_score > 21:
            is_game_over = True
        else:
            choice = input("Type 'y' to get another card, type 'n' to pass: ")
            if choice == "y":
                user_cards.append(deal_card())
            else:
                is_game_over = True

    # -------- COMPUTER TURN --------
    computer_score = calculate_score(computer_cards)
    while computer_score != 0 and computer_score < 17:
        computer_cards.append(deal_card())
        computer_score = calculate_score(computer_cards)

    # -------- FINAL RESULTS --------
    print("\n--- Final Results ---")
    print(f"Your final hand: {user_cards}, final score: {user_score}")
    print(f"Computer's final hand: {computer_cards}, final score: {computer_score}")
    print(compare(user_score, computer_score))

# Replay game
while input("\nDo you want to play a game of Blackjack? type 'y' or 'n': ") == "y":
    play_game()
