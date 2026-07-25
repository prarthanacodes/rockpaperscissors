# This is a Rock, Paper, Scissors game. This is completly fair. Best of three games.
# The computer's choices are pre-determined.
# I wrote r, p, and s to make typing faster, but r means Rock, p means Paper and s means scissors.
# Additionally, when I wrote 1's and 0's for the win_or_lose function, 1 is win and 0 is lose. Draw is neither.
import random
import RockPaperScissorsFunctions
# The variable below is used to check if a round needs to be re-done.
draw = False
# The variable 'score' is to keep track of who won. Initializing it to 0
score = 0
# List
computer_choice_list = ["r", "p", "s"]

computer_choice_1 = computer_choice_list[random.randint(0, 2)]
computer_choice_2 = computer_choice_list[random.randint(0, 2)]
computer_choice_3 = computer_choice_list[random.randint(0, 2)]

# Round 1
user_choice_1 = input("Rock, Paper or Scissors? (r/p/s) ").lower()
user_choice_1 = RockPaperScissorsFunctions.invalid_user_input(user_choice_1)
RockPaperScissorsFunctions.rounds(user_choice_1, computer_choice_1, score)


# Round 2
user_choice_2 = input("Rock, Paper or Scissors? (r/p/s) ").lower()
user_choice_2 = RockPaperScissorsFunctions.invalid_user_input(user_choice_2)
RockPaperScissorsFunctions.rounds(user_choice_2, computer_choice_2, score)


# Round 3
user_choice_3 = input("Rock, Paper or Scissors? (r/p/s) ").lower()
user_choice_3 = RockPaperScissorsFunctions.invalid_user_input(user_choice_3)
RockPaperScissorsFunctions.rounds(user_choice_3, computer_choice_3, score)

# FINAL SCORE!!
if score >= 2:
    print("CONGRATS! YOU WON THIS GAME OF ROCK, PAPER AND SCISSORS!")
else:
    print("Sorry, the computer won. Better luck next time.")
