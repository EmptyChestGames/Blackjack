import random

class CheatCard():
    def __init__(self, name, action):
        self.name = name
        self.action = action
        self.value = 0
    def setValue(self, value):
        if isinstance(self,ValueCheatCard):
            self.value = value
            self.name = f"{self.name}{value}"

class ValueCheatCard(CheatCard):
    def __init__(self, name, action):
        super().__init__(name, action)
        self.value = 0 



def createCheatCard(card):
    if cheats.get(card).get("isValueCard"):
        card = ValueCheatCard(cheats.get(card).get("Name"), cheats.get(card).get("Function"))
        return card
    return CheatCard(cheats.get(card).get("Name"), cheats.get(card).get("Function"))

def drawCard(player=None,value=None, deck=None, players=None):
    value = int(value)
    for i in range(len(deck) - 1):
        if deck[i] == value:
            player.hand.append(deck[i])
            deck.pop(i)
            print(f"{player.name}: Cheat Card! Deck, give me a {value}")
            return 
    print(f"I wanted a {value}. But the damn deck didn't have it")
    return

def forceDraw(player=None, players=None, deck=None, value=None):
    copy = players.copy()
    copy.remove(player)
    targetNum = random.randint(0, len(copy) - 1)
    target = copy[targetNum]
    print(f"{player.name}: {target.name}. Take a Card, NOW!")
    target.firstCard(deck)
    return

def getOutOfBet(player=None, players=None, deck=None, value=None):
    player.safe = True
    print(f"{player.name}: Shield Activated. Try taking my money now")
    return

cheats = {
    "Draw Card":  {
        "Name": f"Draw Card: ",
        "Function": drawCard,
        "isValueCard": True
    },
    "Force Draw":{
        "Name": "Force Draw",
        "Function": forceDraw,
        "isValueCard": False
    },
    "Shield Card":{
        "Name": "Shield Card",
        "Function": getOutOfBet,
        "isValueCard": False
    }
}