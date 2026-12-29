"""Blackjack game logic and the terminal loop.

Rules used here:
- One player against the dealer, no betting yet.
- The dealer draws until reaching 17 or more, then stands (including on soft 17).
- Blackjack (exactly two cards totalling 21) beats a regular 21.
- If both have blackjack, or the totals are equal, it is a push.
- A player who busts loses right away, even if the dealer would also bust.
"""

from blackjack.deck import Deck
from blackjack.hand import Hand

PLAYER_BLACKJACK = "blackjack"
PLAYER_WIN = "win"
DEALER_WIN = "lose"
PUSH = "push"


class Game:
    """Holds the state of the table and applies the rules.

    Nothing in this class calls input() or print(), so it can be tested
    and reused later for a simulation.
    """

    def __init__(self, num_decks=6):
        self.num_decks = num_decks
        self.deck = Deck(num_decks)
        self._reshuffle()
        self.player = Hand()
        self.dealer = Hand()

    def _reshuffle(self):
        self.deck.build()
        self.deck.shuffle()
        self.deck.burn()

    def new_round(self):
        """Reshuffle if the cut card was reached, then deal two cards each."""
        if self.deck.needs_shuffle():
            self._reshuffle()
        self.player = Hand()
        self.dealer = Hand()
        for _ in range(2):
            self.player.add(self.deck.deal())
            self.dealer.add(self.deck.deal())

    def round_is_over_after_deal(self):
        """True if someone has blackjack, so nobody needs to hit."""
        return self.player.is_blackjack() or self.dealer.is_blackjack()

    def player_hit(self):
        self.player.add(self.deck.deal())

    def dealer_play(self):
        while self.dealer.count() < 17:
            self.dealer.add(self.deck.deal())

    def result(self):
        """Return one of PLAYER_BLACKJACK, PLAYER_WIN, DEALER_WIN, PUSH."""
        p, d = self.player, self.dealer
        if p.is_bust():
            return DEALER_WIN
        if p.is_blackjack() and d.is_blackjack():
            return PUSH
        if p.is_blackjack():
            return PLAYER_BLACKJACK
        if d.is_blackjack():
            return DEALER_WIN
        if d.is_bust():
            return PLAYER_WIN
        if p.count() > d.count():
            return PLAYER_WIN
        if p.count() < d.count():
            return DEALER_WIN
        return PUSH


def format_hand(hand):
    return ", ".join(str(card) for card in hand.current)


def show_table(game, hide_dealer=True):
    print()
    if hide_dealer:
        print(f"Dealer shows: {game.dealer.current[0]}")
    else:
        print(f"Dealer has:   {format_hand(game.dealer)} (total {game.dealer.count()})")
    print(f"You have:     {format_hand(game.player)} (total {game.player.count()})")


def ask_choice(prompt, options):
    """Keep asking until the answer is one of the allowed options."""
    while True:
        answer = input(prompt).strip().lower()
        if answer in options:
            return answer
        print(f"Please type one of: {', '.join(options)}")


def print_result(outcome):
    messages = {
        PLAYER_BLACKJACK: "Blackjack! You win (pays 3 to 2).",
        PLAYER_WIN: "You win!",
        DEALER_WIN: "Dealer wins.",
        PUSH: "Push. Nobody wins.",
    }
    print(messages[outcome])


def play_round(game):
    game.new_round()
    show_table(game)

    if not game.round_is_over_after_deal():
        while not game.player.is_bust():
            choice = ask_choice("Hit or stand? (h/s): ", ("h", "s"))
            if choice == "s":
                break
            game.player_hit()
            show_table(game)

        if game.player.is_bust():
            print("You busted!")
        else:
            game.dealer_play()

    show_table(game, hide_dealer=False)
    print_result(game.result())


def play():
    game = Game()
    print("Welcome to Blackjack!")
    while True:
        play_round(game)
        again = ask_choice("\nPlay again? (y/n): ", ("y", "n"))
        if again == "n":
            print("Thanks for playing.")
            break


if __name__ == "__main__":
    play()