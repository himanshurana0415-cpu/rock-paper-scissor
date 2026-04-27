import play
def game(): 
      while True:
        print("Rock Paper Scissor Game")
        print("1.Play")
        print("2.Exit")
        b=int(input("Enter your choice: "))
        if b==1:
            play.play()
        if b==2:
            break
        return