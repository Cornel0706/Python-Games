import random
end = 1
def play():
    global end
    print("Welcome to the Number Guessing Game!")
    print("I am thinking of a number between 1  and 100")
    number = random.randint(1, 100)
    difficulty = input("Choose a difficulty. Type 'easy' or 'hard'.").lower()
    print(number)
    lives = 0

    if difficulty == "easy":
        lives = 10
    elif difficulty == "hard":
        lives = 5
    else:
        print("You typed wrong.")

    while lives > 0:
        if end != 0:
            guess = int(input("Pick a number: "))
            if guess == number:
                print(f"Good job! The number was {number}.")
                end = 0
                return end
            elif guess > number:
                lives -= 1
                print(f"Too high, you now have {lives} lives left!")
                print("Guess again.")
            elif guess < number:
                lives -= 1
                print(f"Too low, you now have {lives} lives left!")
                print("Guess again.")
    print("You lost, you have no more lives left.")
    end = 0
    return end

while end != 0:
    play()
