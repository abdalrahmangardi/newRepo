p1 = input("Player 1 Choose the weapon : ")
p2 = input("Player 2 Choose the weapon : ")




if not p1 == "rock" and not p1 == 'scissors' and not p1 == 'paper': 
    print('Player 1 made an invalid choice!!')

if not p2 == "rock" and p2 == 'scissors' and p2 == 'paper' :
    print('Player 2 made an invalid choice!!')

elif p1 == "rock" and p2 == "scissors":
    print("player 1 wins")

elif p1 == "scissors" and p2 == "rock":
    print("player 2 wins")

elif p1 == "paper" and p2 == "rock":
    print("player 1 wins")

elif p1 == "rock" and p2 == "paper":
    print("player 2 wins")

elif p1 == "paper" and p2 == "scissors":
    print("player 2 wins")

elif p1 == "scissors" and p2 == "paper":
    print("player 1 wins")   
elif p1 == p2 :
    print("IT IS A DRAW")     






