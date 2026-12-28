class Hand:

    def __init__(self):
        self.current = []

    def add(self, card):
        self.current.append(card)

    def count(self):
        total = 0
        ace_count = 0
        for i in self.current:
            total += i.value()
            if i.rank == "A":
                ace_count += 1

        while ace_count > 0 and total > 21:
            total -= 10
            ace_count -= 1
        
        return total

    def is_bust(self):
        if self.count() > 21:
            return True
        return False

    def is_blackjack(self):
        if self.count() == 21 and len(self.current) == 2:
            return True
        return False

    

    


