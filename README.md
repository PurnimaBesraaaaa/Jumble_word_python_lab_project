# Two Player Jumbled Word Game

## A. Project Title and Description.

Project Name: Two Player Jumbled Word Game.

  This is a simple Python game for two players. In this game, a random five-letter word is selected from the internet and its letters are shuffled. Players have to guess the correct word. The player who gets more correct  answers wins the game.

## B. Problem Statement.

  To create a simple word guessing game where two players can play in turns, guess jumbled words and earn points for correct answers.

## C. Project Objectives

- To create a simple two-player game using Python.
- To generate random words.
- To shuffle the letters of a word.
- To check the player's answer.
- To calculate and display scores.
- To find the winner at the end of the game.

## D. Algorithm / Logic Flow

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

## E. Project Directory Tree


Jumble_word_python_lab_project/<br>
│<br>
├── main.py<br>
├── README.md<br>
├── requirements.txt<br>
├── LICENSE<br>
├── .gitignore<br>
├── game_output.csv<br>
│<br>
└── screenshots/<br>
&nbsp;&nbsp;&nbsp;&nbsp;├── screenshot(1).png<br>
&nbsp;&nbsp;&nbsp;&nbsp;└── screenshot(2).png


## F. Software Requirements and Dependencies

- Programming Language: Python
- IDE: Google Colab / VS Code / PyCharm
- Libraries:
  - random (built-in Python module)
  - requests (used to get random words from the internet)
- Internet Connection: Required to get random words from the API.

## G. Installation and Execution Instructions

**Step 1:** Install Python on your computer.

**Step 2:** Install the required library using:

```bash
pip install requests
```

**Step 3:** Download or clone the project repository.

**Step 4:** Open the project folder in your IDE or terminal.

**Step 5:** Run the Python program using:

```bash
python main.py
```

**Step 6:** Enter the number of rounds and start playing the game.


## H. Description and Functionality of Each File

File Name| Description
jumbled_word_game.py| Contains the main Python code for the game.
README.md| Contains project information and instructions.
requirements.txt| Contains the external library required to run the project.

## I. Python Source Files and Output Files

Python Source File| Output File
jumbled_word_game.py| No separate output file. The game output is displayed directly on the screen.


## Sample Output Screenshots

### Game Execution
![Game Output](Screenshot%20(1).png)

### Final Scores
![Final Scores](Screenshot%20(2).png)


## J. Team members:

| Student Name | University Roll No. | Individual Contribution |
|---|---|---|
| PRITOM MONDAL | [120016254024] | [Prepared the game algorithm and logic flow.] |
| PURNIMA BESRA | [120016254025] | [Managed GitHub repository, README documentation and project uploads.] |
| RAHUL KUMAR | [120016254026] | [Managed hard copies, printouts and project documentation.] |
| MANAS MONDAL | [250159] | [Developed the Python game code and implemented the main logic.] |
| PUNIT PATEL | [250161] | [Assisted with GitHub repository management and project uploads & making project report.] |

All team members participated in the project and understood the overall working of the program.

## K. Testing and Validation

The project was tested with different inputs to check its working and accuracy.

| Test Case | Input | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| 1 | Valid number of rounds | Game starts successfully | Game started successfully | Pass |
| 2 | Correct guessed word | Player gets a point | Score updated correctly | Pass |
| 3 | Incorrect guessed word | No point is awarded | No point awarded | Pass |

## L. Limitations and Future Scope

### Limitations
- The game uses a limited collection of words.
- It requires user input to play.
- The game is currently text-based.
- It supports only two players.

### Future Scope
- More words and difficulty levels can be added.
- A graphical user interface (GUI) can be developed.
- More players can be included.
- A timer can be added to make the game more interesting.

## M. References and Acknowledgements

### References
1. Python Official Documentation – https://docs.python.org/3/
2. Requests Library Documentation – https://requests.readthedocs.io/

### Acknowledgements
We would like to express our sincere gratitude to our Lab Instructor, Dr. Kingsuk Majumdar, and STA, Mr. Rathin Roy, for their guidance and support throughout this Python Mini Project.


