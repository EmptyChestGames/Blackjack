import random
import time
from cheat import ValueCheatCard

from cheat import createCheatCard

class Player():
    def __init__(self, name, cash=500, health = 2):
        self.name = name
        self.hand = []
        self.invisibleCard = 0
        self.cash = cash
        self.cheats = None
        self.bankrupt = False
        self.health = health
        self.safe = False
    def firstCard(self, deck):
        print(f"{self.name} got a {deck[0]}\n")
        self.hand.append(deck.pop(0))
        if self.getCurrentValue() > 21:
            print(f"{self.name}: Damn you! I busted because of you!")
    def drawCard(self,deck):
        print(f"{self.name}: Hit me! \n - Drew: {deck[0]}🃏\n")
        self.hand.append(deck.pop(0))
    def drawHiddenCard(self, deck): 
        card = deck.pop(0)
        self.invisibleCard = card
        return card
    def getCurrentValue(self):
        return self.invisibleCard + sum(self.hand)
    def showHand(self):
        hand = self.hand.copy()
        hand.insert(0, self.invisibleCard)
        return hand
    def drawCheatCard(self):
        card = createCheatCard(roll_cheat_card())
        card.setValue(random.randint(1,11))
        self.cheats = card
    def takeDamage(self):
        self.health -= 1


class Bot(Player):
    def __init__(self, name, cash=500):
        super().__init__(name, cash)
        self.riskThreshold = random.randint(4, 7)
    def determinePlay(self, modifier):
        time.sleep(random.uniform(2 / modifier, 3 / modifier))
        toTwentyOne = 21 - self.getCurrentValue()
        if toTwentyOne < self.riskThreshold:
            value  = isinstance( self.cheats, ValueCheatCard)
            # This is to ensure if they play a Draw Card, they don't bust
            if value and self.cheats.value + self.getCurrentValue() < 22:
                return 2
            # If it's not a Draw Card, then it's always safe to play at the end of a turn.
            elif not value and self.cheats != None:
                return 2
            return 1
        elif toTwentyOne >= self.riskThreshold:
            return 0

# (CheatCard class/builder, weight)
CHEAT_CARD_POOL = [
    ("Draw Card", 40),       # common     
    ("Force Draw", 15), 
    ("Shield Card", 10)       # rare (cuts down the spam)
]

def roll_cheat_card():
    cards, weights = zip(*CHEAT_CARD_POOL)
    return random.choices(cards, weights=weights, k=1)[0]
