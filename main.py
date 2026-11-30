from manage_cards import create_deak,get_card,draw_card
from game import turn_player,computer_turn,hand_total
def run():
 while True:
    print("1. play turn.")
    print("2. exit.")
    choice = input("chpice: ")
    if choice == "1":

        cards = create_deak()
        player_hand = []
        computer_hand = []
        player = turn_player(cards,player_hand)
        if player == False:
           return "You losse!"
        computer = computer_turn(cards,computer_hand)
        if computer == False:
            return "Computer loss!"
     
        if hand_total(computer_hand) > hand_total(player_hand):
           return "Computer win"
        elif hand_total(computer_hand) < hand_total(player_hand):
            return "Player win"
    if choice == "2":
        continue
print(run())

   
   
    









   


