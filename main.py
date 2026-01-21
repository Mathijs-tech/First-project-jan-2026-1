import random

print("Today we are playing rock, paper and scissors.")
choices = ["rock" , "paper" , "scissors"]
players_choice= input("Choose rock, paper or scissors:"" ") . lower()
if players_choice not in choices:
  print("Enter a valid choice. ")
print(f"You chose {players_choice}")
computers_choice = random.choice (choices)
if ((players_choice == "rock") or (players_choice == "paper") or (players_choice == "scissors")):
  print(f" The bot chose {computers_choice}")

if computers_choice == players_choice:
  print("It's a Tie!")
elif ((computers_choice == "rock" 
and players_choice == "scissors") 
or (computers_choice == "scissors" 
and players_choice == "paper" ) 
or ( computers_choice == "paper" 
and players_choice== " rock")):
  print( "To bad! The computer won")
elif(( players_choice == "rock" and computers_choice == "scissors") or (players_choice == "scissors"  and computers_choice== "paper" )  or ( players_choice == "paper"  
and computers_choice== "rock")):
  print( "Congratulations! You won.")
print("The bot invites you for a rematch")
options= ["yes" , "no"]
question= input(" Do you accept? yes/no  ")
if question not in options:
  question = input( "Enter yes/no  ")
if question == "yes":
  print("Rerun game to play again")
elif question != "yes":
  print(" Game over.")
  print( "Thanks for playing!")

