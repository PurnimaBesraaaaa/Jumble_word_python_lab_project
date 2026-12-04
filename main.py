import random
import requests

print("WELCOME TO JUMBLED WORD GAME")

score = 0
used_words = []

rounds = int(input("How many rounds do you want to play? "))
for i in range(rounds):

    while True:
        response = requests.get(
            "https://random-word-api.herokuapp.com/word?length=5"
        )

        word = response.json()[0]

        if word not in used_words:
            used_words.append(word)
            break

    letters = list(word)
    random.shuffle(letters)

    jumbled = "".join(letters)

    while jumbled == word:
        random.shuffle(letters)
        jumbled = "".join(letters)

    print("\nJumbled word:", jumbled)

    answer = input("Guess the word: ")

    if answer.lower() == word:
        print("Correct answer!")
        score += 1
    else:
        print("Wrong answer!")
        print("Correct word:", word)

print("\nGame Over!")
print("Your score:", score, "out of",rounds)