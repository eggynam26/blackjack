import random
from blackjack.card import Card

class Deck:
    

    def __init__(self, num_decks=1):
        self.cards = []
        self.num_decks = num_decks
        self.build()
        self.shuffle()
        self.cut_position = int(len(self.cards) * 0.25)


    def build(self):
        self.cards = []
        for i in range(self.num_decks):
            for s in Card.SUITS:
                for r in Card.RANKS:
                    self.cards.append(Card(r,s))

    def shuffle(self):
        random.shuffle(self.cards)

    def burn(self):
        self.cards = self.cards[1:]

    def deal(self):
        if len(self.cards) == 0:
            self.build()
            self.shuffle()
        
        return self.cards.pop()

    def __len__(self):
        return len(self.cards)

    def needs_shuffle(self):
        return len(self.cards) < self.cut_position
    
    

                

