import robo
def play():
    print("Lets Start the game")
    print("Choose")
    print("1.ROCK")
    print("2.PAPER")
    print("3.Scissor")
    z=int(input("Enter your choice: "))
    if z==1:
        f="Rock"
    elif z==2:
        f="Paper"
    elif z==3:
        f="Scissor"
    else:
        print("Invalid input")
    g=robo.robo()
    print("computer Choosed ",g )
    if g==f:
        print("Both Choosed Same | TIE ")
    if f=="Paper" and g=="Rock":
        print("Player Wins")
    if f=="Paper" and g=="Scissor":
        print("Computer Wins")
    if f=="Rock" and g=="Paper":
        print("Computer Wins")
    if f=="Rock" and g=="Scissor":
        print("Player Wins")
    if f=="Scissor" and g=="Paper":
        print("Player Wins")
    if f=="Scissor" and g=="Rock":
        print("Computer Wins")
    return