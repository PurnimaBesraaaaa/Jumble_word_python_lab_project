
import csv
import random
import requests

def jumbled_word_game():

    print("WELCOME TO TWO PLAYER JUMBLED WORD GAME!")

    player1_score = 0
    player2_score = 0

    rounds = int(input("How many rounds do you want to play? "))

    # Creating CSV file
    with open("game_output.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Turn", "Player", "Jumbled Word", "Guess",
                         "Correct Word", "Result", "Player 1 Score",
                         "Player 2 Score"])

    player = 1
    game_over = False

    for i in range(rounds * 2):

        if game_over == True:
            break

        print("\nPlayer", player, "your turn!")

        # Getting a random word
        response = requests.get("https://random-word-api.herokuapp.com/word?length=5")
        word = response.json()[0]

        # Shuffling the letters
        letters = list(word)
        random.shuffle(letters)
        jumbled = "".join(letters)

        while jumbled == word:
            random.shuffle(letters)
            jumbled = "".join(letters)

        print("Jumbled word:", jumbled)

        guess = input("Guess the word (or type quit to stop): ")
        guess = guess.lower()

        if guess == "quit" or guess == "exit":
            print("Player", player, "has quit the game.")
            game_over = True
            break

        # Checking the answer
        if guess == word:
            print("Correct answer!")
            result = "Correct"

            if player == 1:
                player1_score = player1_score + 1
            else:
                player2_score = player2_score + 1

        else:
            print("Wrong answer!")
            result = "Wrong"
            print("The correct word was:", word)

        # Saving results in CSV
        with open("game_output.csv", "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([i+1, player, jumbled, guess, word,
                             result, player1_score, player2_score])

        # Showing scores
        print("Player 1 Score:", player1_score)
        print("Player 2 Score:", player2_score)

        # Changing the player
        if player == 1:
            player = 2
        else:
            player = 1

    # Final scores
    print("\nGAME OVER!")
    print("Player 1 Final Score:", player1_score)
    print("Player 2 Final Score:", player2_score)

    # Finding the winner
    if player1_score > player2_score:
        print("Player 1 is the winner!")
    elif player2_score > player1_score:
        print("Player 2 is the winner!")
    else:
        print("The game is a tie!")


jumbled_word_game()
