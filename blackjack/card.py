class Card:

    vals = {"2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8, "9": 9, "10": 10, "J": 10, "Q": 10, "K": 10, "A": 11}
    SUITS = ["Spades" , "Hearts", "Diamonds", "Clubs"]
    RANKS = list(vals)


    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit

    def value(self):
        return self.vals[self.rank]

    def __str__(self):
        return f"{self.rank} of {self.suit}"



        