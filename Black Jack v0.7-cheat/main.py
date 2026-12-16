import random
import time
from names import drawBotName, resetBotNames
from cheat import createCheatCard

version = "Blackjack V0.7-Cheat"

'''
Blackjack Version Changes
- Replaced placeholder name Replacement with a name drawer(definitely not stolen from Real Coup)
- Increased starting cash for new bots to 500 + (round * 50), was 500 + (round * 25)
- Introduced Endless Mode
- Introduced Watch Bots Mode
- Added Cheat Cards(Only one, but more to come)
'''

deck = []
players = []


class Player():
    def __init__(self, name, cash=500):
        self.name = name
        self.hand = []
        self.invisibleCard = 0
        self.cash = cash
        self.cheats = []
        self.bankrupt = False
    def drawCard(self, value = None):
        if value != None:
            print(f"{self.name} drew a {deck[value]}\n")
            self.hand.append(deck.pop(value))
            return
        print(f"{self.name} drew a {deck[0]}\n")
        self.hand.append(deck.pop(0))
    def drawHiddenCard(self): 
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
        card = createCheatCard("Draw Card")
        card.setValue(random.randint(1,11))
        self.cheats.append(card)

class Bot(Player):
    def __init__(self, name, cash=500):
        super().__init__(name, cash)
        self.riskThreshold = random.randint(5, 9)
    def determinePlay(self):
        time.sleep(random.randint(1, 3))
        toTwentyOne = 21 - self.getCurrentValue()
        if toTwentyOne < self.riskThreshold:
            return 1
        else:
            return 0
        


def main_menu():
    resetBotNames()
    print(version)
    print("[0]: Play")
    print("[1] Endless Mode")
    print("[2] Watch Bots Play")
    print("[3]: Quit")
    selection = inputValidation([0, 1, 2, 3])
    if selection == 0:
        main()
    elif selection == 1:
        endlessMode()
    elif selection == 2:
        endlessMode("bots")
    elif selection == 3:
        print("Goodbye!")

def endlessMode(mode = "player"):
    if mode == "bots":
        print("Bot Match!!!")
        initializeBots()
    else:
        print("Endless Mode!!!")
        initializePlayers(input("Enter your Player Name: "))
    turn = 1
    if mode == "player":
        player = players[0]
    while True:
        bet = 25 * turn
        for p in players:
            checkBankruptcy(p, bet, turn)
        ###
        if mode == "player":
            if player.bankrupt == True:
                break
        preTurn(turn)
        print("Do you wish to stay at this Table?")
        print("[0] Yes")
        print("[1] No")
        selection = int(inputValidation([0, 1]))
        if selection == 0:
            createDeck()
            dealCards(mode)
            gameRound(bet)
            turn += 1
        elif selection == 1:
            break
    if mode == "player":
        print("GAME OVER")
        print(f"Rounds Survived: {turn - 1}")
        print(f"Final Cashout: ${player.cash}")
        print(f"FINAL SCORE: {(turn - 1) * player.cash}")
    input("Press Anything to Continue: ")
    main_menu()
        
        

#TODO: Main function that repeats rounds until victory
def main():
    initializePlayers()
    print("You are Jack Daniels. A man who's got himself in some serious trouble.\n You've wrong a crime syndicate known as the BlackJacks, and now you" \
" owe them $50,000.\n Being a janitor at McDonalds, you don't casually have $50,000 on you.\n So now, you must play their game. BlackJack")
    input("Press anything to Continue")
    turn = 1
    player = players[0]
    while player.cash < 50000:
        bet = 25 * turn
        for p in players:
            checkBankruptcy(p, bet, turn)
        ### 
        if player.bankrupt == True:
            break
        preTurn(turn)
        
        createDeck()
        dealCards()
        gameRound(bet)
        turn += 1

    if player.bankrupt:
        print("""
=============================================
           ENDING B: THE FINAL AUDIT 🛑💀
=============================================

The digital display on the table doesn't just flash red—it blacks out entirely. 
For a second, the backroom hums with an unnatural, heavy silence. You reach 
for your stack to place a final bet, but your fingers hit bare, cold felt. 
The chips are gone. The table has swallowed them.

The overhead neon light flickers once, twice, and then snaps into a blinding, 
clinical white. There are no security guards with heavy hands. Instead, the wall 
panels behind the table hiss open with a pneumatic release of pressurized air. 
Out step two tall, faceless enforcers wearing featureless ceramic masks and 
heavy rubber aprons—the housekeeping crew of the syndicate, though they don't clean rooms.

Before you can push away from your chair, thick steel binders snap around your wrists, 
locking you to the armrests with a sickening metallic click. You kick backward, 
shouting out, but your voice is swallowed instantly by the room's damp acoustic tiling.

"Negative balance detected," an automated, synthetic voice echoes from the ceiling 
speakers. "Commencing structural reclamation."

The other players at the table don't even look up. They just stare blankly at their 
cards, entirely unfazed as the table splits right down the center. Mechanical clamps 
latch onto your ankles. As the floor drops away into a subterranean chute beneath 
the casino, the last thing you see is a fresh, randomized deck being shuffled into 
the felt, waiting for the next anonymous profile with a higher starting cash pool to take your place.

The trapdoor slams shut above you in total, absolute darkness.
""")
        print("YOU LOSE!!!")
        input("Type Anything to Return to main Menu")
    else:
        print(f"""
=============================================
           ENDING A: THE CLEANSING 🌟💸
=============================================

The final card hits the felt with a crisp snap. The digital ledger above the 
syndicate table flickers, shifts, and locks solid on a life-changing number: 
${player.cash}. 

For a long moment, the backroom is dead silent. The low hum of the slot machines 
in the distance feels miles away. You slide your massive, towering stacks of chips 
forward, pushing them across the scarred wooden surface until they hit the brass 
rail. 

A heavy, mechanized vault door set into the back wall slowly grinds open, revealing 
a blinding shaft of amber light and stacks of pristine, unblemished currency. 
The debt collectors don't send enforcers this time; they send a stamped, holographic 
ledger marked in blazing green ink: PAID IN FULL.

You stand up, your chair scraping sharply against the floor. No one stops you. 
No one tries to pull you back into the chair for one last hand. You walk past 
the tables, stepping out through the heavy steel back alley doors for the very 
last time. 

The cool night air hits your face, tasting like absolute freedom. The syndicate 
is behind you, the code is beaten, and your pockets are finally heavy with 
legitimate, hard-earned cash. You made it out.
""")
        print("YOU WIN!!!")
        input("Type Anything to Return to main Menu")
    main_menu()

def checkBankruptcy(player, bet, round):
    if player.cash < bet:
        player.bankrupt = True
        print(f"""[SYSTEM NOTIFICATION]: {player.name}'s profile liquidated. Negative balance reached. 
        Purging entity from memory banks... Initializing replacement candidate with upgraded liquidity protocol.
        """)
        if isinstance(player, Bot):
            players.remove(player)
            players.append(Bot(drawBotName(), 500 + (round * 50)))

# Deal Starting Cards
def dealCards(mode="player"):
    for player in players:
        player.hand.clear()
        if mode == "player":
            player.drawHiddenCard()
        else:
            print(f"{player.name}'s Face Down Card: {player.drawHiddenCard()}")
        player.drawCard()

# TODO: Play through a round
def gameRound(bet):
    inPlay = players.copy()
    safe = []
    busted =  []
    while(len(inPlay) != 0):
        for player in list(inPlay):
            if player.getCurrentValue() > 21:
                print(f"{player.name} Busted")
                inPlay.remove(player)
                busted.append(player)
                continue
            hasStayed = turn(player)
            if hasStayed:
                inPlay.remove(player)
                safe.append(player)
            elif player.getCurrentValue() > 21:
                print(f"{player.name} Busted")
                inPlay.remove(player)
                busted.append(player)
    print("And the Winner is...")
    winner = determineWinner(safe, busted)
    print(f"\nWinner: {winner.name.upper()}!!!")
    input("Press Anything to Continue")
    payout(winner, bet)
    return

def payout(winner, bet):
    winner.cash += bet * 3
    losers = players.copy()
    losers.remove(winner)
    for player in losers:
        player.cash -= bet

def preTurn(round):
    bet = round * 25
    print(f"Round {round}\nBet: ${bet}")
    for player in players:
        print(f"- {player.name}: ${player.cash}")
        player.drawCheatCard()
    input("Press anything to Continue")
    return bet

def turn(player):
    if not isinstance(player, Bot):
        print(f"\nYour Turn {player.name}!")
        print("[0]: Hit")
        print("[1]: Stay")
        print("[2]: Cheat Card")
        print(f"Hand: {player.showHand()}")
        print("Cheats:")
        for card in player.cheats:
            print(f"- {card.name}")
        print(f"{player.name}: {player.getCurrentValue()}")
        selection = inputValidation([0,1,2])
    else:
        selection = player.determinePlay()
    if selection == 0:
        player.drawCard()
        return False
    elif selection == 1:
        print(f"{player.name} Stayed")
        return True
    elif selection == 2:
        card = cheatCardMenu(player)
        if card != None:
            card.action(player, card.value, deck)
        return False
        turn(player)

def cheatCardMenu(player):
    if len(player.cheats) == 0:
        print("You have no Cheat Cards")
        return
    counter = 0 
    for card in player.cheats:
        print(f"[{counter}]{card.name}")
        counter += 1
    selection = inputValidation([0, len(player.cheats) - 1])
    card = player.cheats.pop(selection)
    return card


def determineWinner(players, busted):
    winner = None
    highestHand = 0
    for player in players:
        value = player.getCurrentValue()
        if value > highestHand:
            highestHand = value
            winner = player
        elif value == highestHand:
            print(f"{winner.name} tied with {player.name}. COIN FLIP OF DEATH!")
            time.sleep(2)
            if random.randint(1, 2) == 2:
                highestHand = value
                winner = player
    time.sleep(3)

    for player in players:
        if player == winner:
            print(f"(Winner){player.name}: {player.getCurrentValue()}")
        else:
            print(f"{player.name}: {player.getCurrentValue()}")
        time.sleep(0.2)
    for player in busted:
        print(f"(Busted){player.name}: {player.getCurrentValue()}")
        time.sleep(0.2)
    time.sleep(0.5)
    return winner
            

def createDeck():
    global deck
    deck.clear()
    for i in range(4):
        for j in range(11):
            deck.append(j + 1)
    random.shuffle(deck)

def inputValidation(choices):
    while True:
        try:
            choice = int(input("Select an Option: "))
            if choice in choices:
                return choice
        except ValueError:
           print("Invalid Value")


def initializePlayers(playerName = "Jack"):
    global players
    players.clear()
    jack = Player(playerName)
    test1 = Bot(drawBotName())
    test2 = Bot(drawBotName())
    test3 = Bot(drawBotName())
    players = [jack, test1, test2, test3 ]

def initializeBots(playerName = "Jack"):
    global players
    players.clear()
    jack = Bot(drawBotName())
    test1 = Bot(drawBotName())
    test2 = Bot(drawBotName())
    test3 = Bot(drawBotName())
    players = [jack, test1, test2, test3 ]



main_menu()





