#1 for rock
#-1 for paper
#0 for scissors
import random

computer = random.choice([1, -1, 0])
userstr = input("Enter your choice (r for rock, p for paper, s for scissors): ")
userdict = {'r': 1, 'p': -1, 's': 0}
user = userdict.get(userstr)# get() method returns the value for the specified key if key is in dictionary.
# If key is not available then returns default value None.
if user is None:
    print("Invalid choice")
    exit()
elif user == computer:
    print("It's a tie!")
elif (user ==1 and computer ==0) or (user == -1 and computer == 1) or (user == 0 and computer == -1):
    print("You win!")
else:
    print("You lose!")
print("Computer's choice: ", end="")
if computer == 1:
    print("rock")
elif computer == -1:
    print("paper")
else:
    print("scissors")

a = input("Do you want to play again? (y/n): ")
if a == 'y':
    import main
else:
    exit()



