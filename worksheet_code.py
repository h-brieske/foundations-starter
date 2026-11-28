
#Blackjack if else. 
number= input(int("Please give me the sum of your cards' numbers"))
if number == 21:
    print("You win")
if number>0 and number<21:
    print("Add cards to get closer to 21")
if number>21:
    print("Bust: you loose your bet")

