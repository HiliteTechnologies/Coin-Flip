import random 

options =  ["rock","paper","scissors"]

while True: 
    user = input("Rock, paper, or scissors? ").lower()
    computer = random.choice(options)

    print("Computer chose:", computer)

    if user==computer: 
        print("It's a tie!")
    elif (user == "rock" and computer == "scissors")  or \
    (user == "paper" and computer == "rock") or \
    (user == "scissors" and computer == "paper"): 
        print("You win!")
    else:
        print("You lose!")    

    play_again = input("play again? (y/n): ").lower()
    if play_again != "y":
        break

