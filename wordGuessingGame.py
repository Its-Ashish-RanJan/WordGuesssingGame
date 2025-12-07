import random

# user_name = input("What is your name? ")
# print("Good Luck! ", user_name)

print("Guess the characters")

word_list = [
    "Believe",
    "Courage",
    "Hope",
    "Faith",
    "Strength",
    "Passion",
    "Ambition",
    "Wisdom",
    "Growth",
    "Gratitude",
    "Positive",
    "Confident",
    "Inspired",
    "Patient",
    "Honest",
    "Kindness",
    "Loyalty",
    "Humility",
    "Courage",
    "Brave"
]

# Random word select form list
random_word_num = random.randint(0, (len(word_list)) - 1)
random_word = word_list[random_word_num]

def word_for_display(word: str, current_character_index: int = 0):
    result = ""
    for i, char in enumerate(word):
        if i <= current_character_index:
            result += char
        elif i == 0:
            result += char
        else:
            result += " -"
    print(result)

word_for_display(random_word)

turns = 3

# User input and score
correct_guess_count = 0
for i, char in enumerate(random_word):
    if turns == 0:
        break
    else:
        while True:
            if turns == 0:
                break
            user_guess_character = input(f"Guess character {( i + 1)}: ")
            if user_guess_character == char:
                correct_guess_count += 1
                print("Correct!")
                word_for_display(random_word, i)
                break
            elif user_guess_character != char:
                turns -= 1
                print("Wrong guess")
                print("Turns left:", turns)

# Total score eg. 4 out of 5 correct
print("Total score:", correct_guess_count, "out of", len(random_word), "correct")