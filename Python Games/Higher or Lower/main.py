from art import logo
from art import vs
import random
from game_data import data

def get_data(account):
    account_name = account["name"]
    account_description = account["description"]
    account_country = account["country"]
    return f"{account_name}, a {account_description}, from {account_country}."

def check_ans(user_guess, account_a, account_b):
    if account_a > account_b:
        return user_guess == "a"
    else:
        return user_guess == "b"

print(logo)
score = 0
game_should_continue = True

account_b = random.choice(data)

while game_should_continue:
    account_a = account_b
    account_b = random.choice(data)

    if account_a == account_b:
        account_b = random.choice(data)

    print(f"Compare A: {get_data(account_a)}")
    print(vs)
    print(f"Against B: {get_data((account_b))}")

    guess = input("Who has more instagram followers? Type 'A' or 'B'. ").lower()

    print("\n" * 20)
    print(logo)

    a_follower_count = account_a["follower_count"]
    b_follower_count = account_b["follower_count"]

    is_correct = check_ans(guess, a_follower_count, b_follower_count)

    if is_correct:
        score += 1
        print(f"You're right! Your score is now {score}.")
    else:
        print(f"You're wrong! Your score was {score}.")
        game_should_continue = False