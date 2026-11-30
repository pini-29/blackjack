from manage_cards import get_card,draw_card,create_deak
def turn_player(cards,player):
    player.append(get_card(cards))
    player.append(get_card(cards))
    print(f"Your hand: {list(map(lambda p: p[0],player))}. total: {hand_total(player)}")
    while True:
       choice= input("Draw or stand? [d/s]: ")
       if choice == "d":
          draw = draw_card(cards,player)
          print((f"Your hand: {list(map(lambda p: p[0],player))}. total: {hand_total(player)}"))
          if hand_total(player) > 21:
                  return False
       if choice == "s":
          return 
def computer_turn(cards,computer: list):
    computer.append(get_card(cards))
    computer.append(get_card(cards))
    print(f"Computer's hand: {list(map(lambda t: t[0],computer))} | Total: {hand_total(computer)}")
    if hand_total(computer)>= 18:
            return

    while True:
        if hand_total(computer) < 18:
              draw_card(cards,computer)
              print(f"Computer's hand: {list(map(lambda t: t[0],computer))} | Total: {hand_total(computer)}")
        elif hand_total(computer)>=18 and hand_total(computer)<22:
            return "pall"
        else:
            return False
def hand_total(hand):
    total = 0
    ace = False
    for card,num in hand:
        if card == "A":
            ace = True
        total += num
    if total > 21:
        total -= 10
    return total
print(hand_total([("10",10),("20",10),("30",30),("A",40)]))


   
   
    
