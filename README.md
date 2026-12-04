Two Player Jumbled Word Game

1. Project Title and Description

Project Name: Two Player Jumbled Word Game

This is a simple Python game for two players. In this game, a random five-letter word is selected from the internet and its letters are shuffled. Players have to guess the correct word. The player who gets more correct answers wins the game.

2. Problem Statement

To create a simple word guessing game where two players can play in turns, guess jumbled words and earn points for correct answers.

3. Project Objectives

- To create a simple two-player game using Python.
- To generate random words.
- To shuffle the letters of a word.
- To check the player's answer.
- To calculate and display scores.
- To find the winner at the end of the game.

4. Algorithm / Logic Flow

1. Start the program.
2. Display the welcome message.
3. Set both players' scores to zero.
4. Ask the user to enter the number of rounds.
5. Give Player 1 a turn.
6. Get a random five-letter word using an API.
7. Shuffle the letters and display the jumbled word.
8. Ask the player to guess the word.
9. If the answer is correct, increase the player's score by one.
10. If the player types quit or exit, stop the game.
11. Switch turns between Player 1 and Player 2.
12. Display the final scores.
13. Compare the scores and announce the winner.
14. End the program.

5. Project Directory Tree

Jumbled_Word_Game/
│
├── jumbled_word_game.py
├── README.md
└── requirements.txt

6. Software Requirements and Dependencies

- Programming Language: Python
- IDE: Google Colab / VS Code / PyCharm
- Libraries:
  - random (built-in Python module)
  - requests (used to get random words from the internet)
- Internet Connection: Required to get random words from the API.

7. Installation and Execution Instructions

Step 1: Install Python on your computer.

Step 2: Install the required library using:

pip install requests

Step 3: Save the Python code as "jumbled_word_game.py".

Step 4: Run the program using:

python jumbled_word_game.py

Step 5: Enter the number of rounds and start playing.

8. Description and Functionality of Each File

File Name| Description
jumbled_word_game.py| Contains the main Python code for the game.
README.md| Contains project information and instructions.
requirements.txt| Contains the external library required to run the project.

9. Python Source Files and Output Files

Python Source File| Output File
jumbled_word_game.py| No separate output file. The game output is displayed directly on the screen.

10. Team members:
    PRITOM MONDAL(120016254024)
    
    PURNIMA BESRA(120016254025)
    
    RAHUL KUMAR(120016254026)
    
    MANAS MONDAL(2507159)
    
    PUNIT PATEL(2507161)
