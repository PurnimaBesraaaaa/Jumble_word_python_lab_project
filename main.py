import random
import requests

def jumbled_word_game():

    print("WELCOME TO TWO PLAYER JUMBLED WORD GAME!")

    player1_score = 0
    player2_score = 0

    rounds = int(input("How many rounds do you want to play? "))

    player = 1
    game_over = False

    for i in range(rounds * 2):

        if game_over == True:
            break

        print("\nPlayer", player, "your turn!")

        # Getting a random 5-letter word from the internet
        try:
            while True:
                response = requests.get(
                    "https://api.gargantuan.dev/v1/dictionary/random?lang=en",
                    timeout=10
                )
                response.raise_for_status()

                data = response.json()
                word = data["word"].lower()

                if len(word) == 5 and word.isalpha():
                    break

        except (requests.RequestException, ValueError, KeyError, TypeError):
            print("Unable to fetch a word. Please check your internet connection.")
            break

        # Shuffling the letters
        letters = list(word)
        random.shuffle(letters)
        jumbled = "".join(letters)

        # Making sure the jumbled word is not the same
        while jumbled == word:
            random.shuffle(letters)
            jumbled = "".join(letters)

        print("Jumbled word:", jumbled)

        guess = input("Guess the word (or type quit to stop): ")
        guess = guess.lower()

        # Checking if player wants to quit
        if guess == "quit" or guess == "exit":
            print("Player", player, "has quit the game.")
            game_over = True
            break

        # Checking the answer
        if guess == word:
            print("Correct answer!")

            if player == 1:
                player1_score = player1_score + 1
            else:
                player2_score = player2_score + 1

        else:
            print("Wrong answer!")
            print("The correct word was:", word)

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
