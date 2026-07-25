import random
computer_choice_list = ["r", "p", "s"]


def invalid_user_input(user_choice):
    if user_choice != "r" and user_choice != "p" and user_choice != "s":
        print("Invalid response.")
        user_choice = input("Rock, Paper, or Scissors? (r/p/s) ").lower()
        # This one works as expected
    return user_choice


def draws(draw):
    if draw == True:
        print("It was a draw!\nGo again!")
        draw_computer_choice = computer_choice_list[random.randint(0, 2)]
        user_draw_input = input("Rock, paper, or scissors? (r/p/s) ").lower()
        invalid_user_input(user_draw_input)
        determining_round_wins(user_draw_input, draw_computer_choice)


def determining_round_wins(user_choice, computer_choice):
    if user_choice == "r" and computer_choice == "r":
        draw = True
        draws(draw)
    elif user_choice == "r" and computer_choice == "p":
        draw = False
        draws(draw)
        print("The computer chose paper.\nThe computer wins this round!")
        return 0
    elif user_choice == "r" and computer_choice == "s":
        draw = False
        draws(draw)
        print("The computer chose scissors\nYou win this round!")
        return 1
    elif user_choice == "p" and computer_choice == "p":
        draw = True
        draws(draw)
    elif user_choice == "p" and computer_choice == "s":
        draw = False
        draws(draw)
        print("The computer chose scissors.\nThe computer wins this round!")
        return 0
    elif user_choice == "p" and computer_choice == "r":
        draw = False
        draws(draw)
        print("The computer picked rock.\nYou win this round!")
        return 1
    elif user_choice == "s" and computer_choice == "s":
        draw = True
        draws(draw)
    elif user_choice == "s" and computer_choice == "r":
        draw = False
        draws(draw)
        print("The computer picked rock.\nThe computer wins this round!")
        return 0
    elif user_choice == "s" and computer_choice == "p":
        draw = False
        draws(draw)
        print("Computer picked paper.\nYou win this round!")
        return 1
    else:
        print("Something is fishy")


def rounds(user_input, computer_choice, score):
    user_input = invalid_user_input(user_input)
    win_or_lose = determining_round_wins(user_input, computer_choice)
    if win_or_lose == 1:
        score += 1
    print(f"Your current score is: {score}")
