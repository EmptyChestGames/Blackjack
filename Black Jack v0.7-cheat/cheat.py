import random

class CheatCard():
    def __init__(self, name, action):
        self.name = name
        self.action = action
        self.value = 0
    def setValue(self, value):
        self.value = value
        self.name = f"{self.name}{value}"

class ValueCheatCard(CheatCard):
    def __init__(self, name, action):
        super().__init__(name, action)
        self.value = 0 



def createCheatCard(card):
    value = random.randint(1, 11)
    if value != None:
        card = ValueCheatCard(cheats.get(card).get("Name"), cheats.get(card).get("Function"))
        return card
    return CheatCard(cheats.get(card).get("Name"), cheats.get(card).get("Function"))

def drawCard(player,value, deck):
    value = int(value)
    for i in range(len(deck) - 1):
        if deck[i] == value:
            player.hand.append(deck[i])
            deck.pop(i)
            print(f"{player.name} used a Draw Card Cheat! They drew a {value}")
            return 
    print("Card is not in deck. Cheat Card Discarded")
    return

cheats = {
    "Draw Card":  {
        "Name": f"Draw Card: ",
        "Function": drawCard
    }
}