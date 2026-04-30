import random

def play():

    while True:

        user = input("Enter one letter such that 's' stands for scissor, 'p' for paper and 'r' for rock: ").lower()

        if user in ['r', 's', 'p']:
            break

        else:
            print("You didn't choose any of the required options: either 'r', 's' or 'p'. Try again!")
            continue

    computer = random.choice(['r', 's', 'p'])

    if user == computer:
        print("This is a tie! No winner!")

    if is_a_win(user, computer):
        return 'Congratulations! You won!'
    
    return 'You lost!'


    def is_a_win(user, computer):

        if (user == 'r' and computer == 's') or (user == 's' and computer == 'p') or (user == 'p' and computer == 'r'):
            return True

