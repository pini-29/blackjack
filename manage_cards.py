import random
def create_deak():
    cards = []
    for n in range(4):
       for i in range(1,11):
          cards.append((str(i),i))
    for i in range(3):
       cards.append(("K",10))
       cards.append(("Q",10))
       cards.append(("K",10))
       cards.append(("A",11))
    random.shuffle(cards)
    return cards


def get_card(cards):
   card = random.choice(cards)
   return card

def draw_card(cards,hand: list):
    hand.append(get_card(cards))