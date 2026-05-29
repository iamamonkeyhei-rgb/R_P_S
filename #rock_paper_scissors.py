#rock_paper_scissors

import random

while True:
    u_a == str(input("Rock, paper or scissors?"))
    l = ("Rock","Paper","Scissors")
    c_a == random.choice(l)
    print("Computer chose", c_a)
    if u_a == c_a:
        print("Tie")
    elif u_a == "Rock":
        if c_a == "Paper":
            print("Computer won")
        else:
            print("You won")
    elif u_a == "Paper":
        if c_a == "Scissors":
            print("Computer won")
        else:
            print("You won")
    elif u_a == "Scissors":
        if c_a == "Rock":
            print("Computer won")
        else:
            print("You won")
    else:
        print("Wrong input")
    
    p = int(input("Again"))