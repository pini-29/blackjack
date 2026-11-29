import random
def create_deak():
    cards = []
    for n in range(4):
       for i in range(1,11):
          cards.append((str(i),i))
    # for i in range(3):
    #    cards.append(("K",10))
    #    cards.append(("Q",10))
    #    cards.append(("K",10))
    #    cards.append(("A",11))
    random.shuffle(cards)
    return cards

def get_card(cards):
   card = random.choice(cards)
   return card

def draw_card(cards,hand: list):
    hand.append(get_card(cards))


def turn_player(cards,player):
    player.append(get_card(cards))
    player.append(get_card(cards))
    print(f"Your hand: {list(map(lambda p: p[1],player))}. total: {sum(list(map(lambda p: p[1],player)))}")
    while True:
       choice= input("Draw or stand? [d/s]: ")
       if choice == "d":
          draw = draw_card(cards,player)
          print((f"Your hand: {list(map(lambda p: p[1],player))}. total: {sum(list(map(lambda p: p[1],player)))}"))
          if  sum(list(map(lambda p: p[1],player)))> 21:
                  return False
       if choice == "s":
          return 
def computer_turn(cards,computer: list):
    computer.append(get_card(cards))
    computer.append(get_card(cards))
    
    print(f"Computer's hand: {list(map(lambda t: t[1],computer))} | Total: {sum(list(map(lambda t: t[1],computer)))}")
    if sum(list(map(lambda p: p[1],computer))) >= 18:
            return 
    while True:
        if sum(list(map(lambda p: p[1],computer))) >= 18:
                    break
        computer.append(get_card(cards))
    if sum(list(map(lambda p: p[1],computer))) > 21:
         return False
    return
def hand_total(hand):
    # מחשבים את סכום הערכים של כל הקלפים ביד
    return sum(card[1] for card in hand)
    


def run():
   cards = create_deak()
   player_hand = []
   computer_hand = []
   player = turn_player(cards,player_hand)
   if  player == False:
        return "you loss!"
   computer = computer_turn(cards,computer_hand)
   if not computer:
        return "you loss!"
   player_score = hand_total(player_hand)
   computer_score = hand_total(computer_hand)

   if player_score > computer_score:
        return "player win!"
   elif player_score < computer_score:
        return "computer win!"
   else:
        return "tie!" 
print(run())
   
   
    









   


