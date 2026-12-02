import random
import datetime

rock = "rock"
scissors = "scissors"
paper = "paper"
r = "r"
s = "s"
p = "p"
greeting = "unknown"
x = datetime.datetime.now()

hour_now = int(x.strftime("%H"))
def greet_player():
    global greeting
    if hour_now < 12 and hour_now > 7:
        greeting = "Good Morning"
    elif hour_now > 12 and hour_now < 20:
        greeting = "Good Evening"
    elif hour_now == 12:
        greeting = "Hello"
    elif hour_now < 7:
        greeting = "You're an early bird"
    elif hour_now > 20:
        greeting = "Yaaaawwwwnnnn, You should go to bed"

def accept_valid_input():
    player_rps_choice = None
    while True: 
        
        print('Please enter \n"rock" or "r" for rock\n"paper" or "p" for paper\n"scissors" or "s" for scissors ')
        player_rps_choice_unstripped = input() 
        player_rps_choice_uncapped = player_rps_choice_unstripped.strip()
        player_rps_choice = player_rps_choice_uncapped.lower()
        if player_rps_choice == rock: 
            
            print(f"You have chosen {player_rps_choice}")
            return player_rps_choice
        elif player_rps_choice == paper:
                    
                    print(f"You have chosen {player_rps_choice}")
                    return player_rps_choice
        elif player_rps_choice == scissors:
                    
                    print(f"You have chosen {player_rps_choice}")
                    return player_rps_choice
        elif player_rps_choice == r: # bug no.1
                    player_rps_choice = rock
                    print(f"You have chosen {player_rps_choice}")
                    return player_rps_choice
        elif player_rps_choice == p:
                            player_rps_choice = paper
                            print(f"You have chosen {player_rps_choice}")
                            return player_rps_choice
        elif player_rps_choice == s:
                            player_rps_choice = scissors
                            print(f"You have chosen {player_rps_choice}")
                            return player_rps_choice
def random_computer_decision():
    choice = ["rock","paper","scissors"]
    computer_choice = random.choice(choice)
    print (f"The computer chose {computer_choice}")
    return computer_choice
def who_won(player_rps_choice,computer_choice):
    winning_decision = None
    if player_rps_choice == rock and computer_choice == paper:
        winning_decision = "Computer wins, AI WILL TAKE OVER THE WORLD ONE DAY!"
    elif player_rps_choice == scissors and computer_choice == rock:
        winning_decision = "Computer wins, AI WILL TAKE OVER THE WORLD ONE DAY!"
    elif player_rps_choice == paper and computer_choice == scissors:
        winning_decision = "Computer wins, AI WILL TAKE OVER THE WORLD ONE DAY!"
    elif player_rps_choice == scissors and computer_choice == paper:
        winning_decision = name + " won! Computer is sad 😭"
    elif player_rps_choice == paper and computer_choice == rock:
        winning_decision = name + " won! Computer is sad 😭"
    elif player_rps_choice == rock and computer_choice == scissors:
        winning_decision = name + " won! Computer is sad 😭"
    elif player_rps_choice == scissors and computer_choice == scissors:
        winning_decision = "It's a tie!"
    elif player_rps_choice == rock and computer_choice == rock:
        winning_decision = "It's a tie!"
    elif player_rps_choice == paper and computer_choice == paper:
        winning_decision = "It's a tie!"
    return winning_decision
def accept_player_name():
    while True:
        print("Please enter your first name: ")
        name = input().strip().title()
        if name == "" or '' or name == None:
            print("Oops. Your name cannot be blank. ")
        else:
            return name
            
print("This is a game of Rock, Paper, Scissors")
name = accept_player_name()
greet_player()
#should be greeting based on time ↓
print(f"{greeting}, {name}! Let's play RPS.")
while True:    
    computer_choice = None
    player_rps_choice = None
    #calling section ↓
    player_rps_choice = accept_valid_input() 
    computer_decision = random_computer_decision()
    winner = who_won(player_rps_choice,computer_decision)
    print(winner)
    print("Would you like to play again? (y/n)")
    play_again = input()
    if play_again == "n":
        print("Now computer is sad because he doesnt have a friend to play RPS with \1F5B3")
        break
    elif play_again == "y":
        print("i think i will win. Let's find out!")
        continue
    else:
        print("Invalid input. You aren't educated enough to play RPS with me! :-P")
        break