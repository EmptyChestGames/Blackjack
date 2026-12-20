import time
import random
from ui import *
from objects import Bot
import math
from names import drawBotName
from helper_functions import *

house = Bot("House")

def checkBankruptcy(player, bet, round, players):
    if player.cash < bet:
        player.bankrupt = True
        print(f"""💀{Colors.RED}{Colors.BOLD}[LIQUIDATION NOTICE]{Colors.RESET}{Colors.GRAY}: {player.name}'s profile has reached negative balance.
         Initializing extermination and replacement procedure{Colors.RESET}💀\n
         {player.name}: WAIT! I CAN STILL PA-....
        """)
        if isinstance(player, Bot):
            players.remove(player)
            players.append(Bot(drawBotName(), 500 + (round * 50)))

def checkHealth(player):
    if player.health == 0:
        print(f"""💀{Colors.RED}{Colors.BOLD}[LIQUIDATION NOTICE]{Colors.RESET}{Colors.GRAY}: {player.name} eliminated from the game{Colors.RESET}💀
                """)


# Deal Starting Cards
def dealCards(players, deck, mode="player"):
    for player in players:
        player.hand.clear()
        if mode == "player":
            player.drawHiddenCard(deck)
        else:
            print(f"{player.name}'s Secret 🃏: {player.drawHiddenCard(deck)}")
        player.firstCard(deck)

# TODO: Play through a round
def gameRound(bet, players, deck,  mode="Standard"):
    inPlay = players.copy()
    safe = []
    busted =  []
    while(len(inPlay) != 0):
        for player in list(inPlay):
            if player.getCurrentValue() > 21:
                inPlay.remove(player)
                busted.append(player)
                continue
            hasStayed = turn(player, players, deck)
            if hasStayed:
                inPlay.remove(player)
                safe.append(player)
            elif player.getCurrentValue() > 21:
                print(f"💥{player.name}: Damnit! I Busted")
                inPlay.remove(player)
                busted.append(player)
    for player in safe:
        if player.getCurrentValue() > 21:
            safe.remove(player)
            busted.append(player)
    if mode == "Standard":
        winner = determineWinner(safe, busted)
        print(format_row(f"{Colors.CYAN}\n💸 Winner: {winner.name.upper()}!!!{Colors.RESET}"))
        input("Press Anything to Continue")
        payout(winner, bet, players)
    elif mode == "BR":
        determineSafe(safe, busted)

    return

def payout(winner, bet, players):
    losers = []
    for p in players:
        if not p.safe or winner == p:
            losers.append(p)

    winner.cash += bet * len(losers)
    for player in losers:
        player.cash -= bet

def preTurn(round, players, mode="Standard"):
    for p in players:
        p.safe = False
    bet = round * 25
    if mode == "Standard":
        print(f"{Colors.BOLD}{Colors.RED}Round {round}{Colors.RESET} = Bet: {money_string(bet)}")
    if mode == "Standard":
        for player in players:
            print(format_row(f" ({money_string(player.cash)}) {player.name} "))
            player.drawCheatCard()
    elif mode == "BR":
        for player in players:
            print(format_row(f" ❤️:({player.health}) {player.name} "))
            player.drawCheatCard()
        print(f"Players Remaining: {len(players)}")
    input("Press anything to Continue")
    return bet

def turn(player, players, deck):
    if not isinstance(player, Bot):
        print(f"\nYour Turn {player.name}!")
        print(format_row(f"{Colors.RED}[0]: Hit{Colors.RESET}"))
        print(format_row(f"{Colors.GREEN}[1]: Stay{Colors.RESET}"))
        print(format_row(f"{Colors.PURPLE}[2]: Cheat Card{Colors.RESET}"))
        print(format_row(f"{Colors.GRAY}Hand: {player.showHand()}{Colors.RESET}"))
        print(format_row(f"{Colors.PURPLE}Cheat:{getName(player.cheats)}{Colors.RESET}"))
        print(format_row(f"{player.name}: {player.getCurrentValue()}"))
        selection = inputValidation([0,1,2])
    else:
        selection = player.determinePlay(len(players))
    if selection == 0:
        player.drawCard(deck)
        if not isinstance(player, Bot):
            time.sleep(1.5)
        return False
    elif selection == 1:
        print(f"{player.name}: I'll Stay\n")
        return True
    elif selection == 2:
        card = player.cheats
        if card != None:
            card.action(player=player, players=players, deck=deck, value=card.value)
            player.cheats  = None
            time.sleep(0.5)
        return False




def determineWinner(players, busted):
    print("And the Winner is...")
    if len(players) == 0:
        return house
    winner = None
    highestHand = 0
    for player in players:
        value = player.getCurrentValue()
        if value > highestHand:
            highestHand = value
            winner = player
        elif value == highestHand:
            print(f"{Colors.RED}{Colors.BOLD}COIN FLIP OF DEATH!{Colors.RESET}\n{winner.name} ⚔️ {player.name}. ")
            time.sleep(2)
            if random.randint(1, 2) == 2:
                highestHand = value
                winner = player
    time.sleep(3)

    for player in players:
        if player == winner:
            print(format_row(f"💸 {Colors.CYAN}{player.name}: {player.getCurrentValue()}{Colors.RESET}"))
        elif player.safe:
            print(format_row(f"🛡️ {Colors.GREEN}{player.name}: {player.getCurrentValue()}{Colors.RESET}"))
        else:
            print(format_row(f"{player.name}: {player.getCurrentValue()}"))
        time.sleep(0.2)
    for player in busted:
        if player.safe:
            print(format_row(f"🛡️ {Colors.GREEN}{player.name}: {player.getCurrentValue()}{Colors.RESET}"))
        else:
            print(format_row(f"{Colors.GRAY}💥 {player.name}: {player.getCurrentValue()}{Colors.RESET}"))
        time.sleep(0.2)
    time.sleep(0.5)
    return winner

def determineSafe(players, busted):
    print("The Results are!!!")
    time.sleep(3)
    place = 0
    total = len(players) + len(busted)
    players.sort(key=lambda p: p.getCurrentValue(), reverse=True)
    for player in players:
        if place < math.floor(total / 2):
            print(format_row(f" {Colors.GREEN}{player.name}: {player.getCurrentValue()}{Colors.RESET}"))
        elif player.safe:
            print(format_row(f"🛡️ {Colors.GREEN}{player.name}: {player.getCurrentValue()}{Colors.RESET}"))
        else:
            print(format_row(f"{Colors.GRAY}💔 {player.name}: {player.getCurrentValue()}{Colors.RESET}"))
            player.takeDamage()
        place += 1
        time.sleep(0.2)
    for player in busted:
        if player.safe:
            print(format_row(f"🛡️ {Colors.GREEN}{player.name}: {player.getCurrentValue()}{Colors.RESET}"))
        else:
            print(format_row(f"{Colors.GRAY}💔💥 {player.name}: {player.getCurrentValue()}{Colors.RESET}"))
        player.takeDamage()
        time.sleep(0.2)
    input("Press Anything to Continue")
            

def createDeck(deck, amount=4):
    deck.clear()
    for i in range(amount):
        for j in range(11):
            deck.append(j + 1)
    random.shuffle(deck)