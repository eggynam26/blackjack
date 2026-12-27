class Card:

    vals = {"2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8, "9": 9, "10": 10, "J": 10, "Q": 10, "K": 10, "A": 11}
    
    def __init__(self, rank, face):
        self.rank = rank
        self.face = face

    def value(self):
        return vals[self.rank]

    def __str__(self):
        return f"{self.rank} of {self.face}"


c = Card("K", "spades")
print(c)           # K of spades
print(c.value())   # 10
print(Card("A", "hearts").value())   # 11
        