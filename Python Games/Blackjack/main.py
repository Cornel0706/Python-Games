import random
import art

def deal_card():
    """Returns a random card from the deck."""
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    card = random.choice(cards)
    return card

def calculate_scores(cards):
    """Take a list of cards and calculates the score  in the cards."""
    if sum(cards) == 21 and len(cards) == 2:
        return 0
    elif 11 in cards and sum(cards) > 21:
        cards.remove(11)
        cards.append(1)
    return sum(cards)

def compare(u_score, d_score):
    if u_score == d_score:
        return "Draw!"
    elif  d_score == 0:
        return "Lose, opponent has a blackjack!"
    elif u_score == 0:
        return "You win with a blackjack!"
    elif u_score > 21:
        return "You lost, over 21."
    elif d_score > 21:
        return "You win, dealer has over 21."
    elif u_score > d_score :
        return "You win!"
    else:
        return "You lose!"
def play_game():
    print(art.logo)
    user_cards = []
    dealer_cards = []
    dealer_score = -1
    user_score = -1
    is_game_over = False

    for i in range(2):
        user_cards.append(deal_card())
        dealer_cards.append(deal_card())
    while not is_game_over:
        user_score = calculate_scores(user_cards)
        dealer_score = calculate_scores(dealer_cards)
        print(f"Your cards : {user_cards}, current score : {user_score}.")
        print(f"Dealer's first card : {dealer_cards[0]}.")


        if user_score == 0 or dealer_score == 0 or user_score > 21 :
            is_game_over = True
        else:
            draw_another = input("Do you want to draw another card? 'yes' or 'no'.")
            if draw_another == "yes":
                user_cards.append(deal_card())
            else:
                is_game_over = True

    while dealer_score != 0 and dealer_score < 17:
        dealer_cards.append(deal_card())
        dealer_score = calculate_scores(dealer_cards)
    print(f"Your final hand is: {user_cards} and your final score is: {user_score}.")
    print(f"Dealer's final hand is: {dealer_cards} and his final score is: {dealer_score}.")
    print(compare(user_score, dealer_score))


while input("Do you want to play a game of Blackjack? Type 'y' or 'n': ") == "y":
    print("\n"*100)
    play_game()

