import random

user_score=0
computer_score=0
choices=["rock","paper","scissors"]

while True:
    print("\nRock Paper Scissors")
    print("Type: rock, paper, or scissors")
    user=input("Your choice: ").lower()
    if user not in choices:
        print("Invalid choice.")
        continue
    computer=random.choice(choices)
    print("You chose:",user)
    print("Computer chose:",computer)
    if user==computer:
        print("It's a tie!")
    elif (user=="rock" and computer=="scissors") or (user=="paper" and computer=="rock") or (user=="scissors" and computer=="paper"):
        print("You win!")
        user_score+=1
    else:
        print("Computer wins!")
        computer_score+=1
    print(f"Score - You: {user_score} | Computer: {computer_score}")
    if input("Play again? (yes/no): ").lower()!="yes":
        print("Final Score - You:",user_score,"Computer:",computer_score)
        break
