from names import drawBotName, resetBotNames
from dependenicies import *

version = "Blackjack V0.8-Deal"

'''
Blackjack Version Changes
- Updated Several UI features
- Changed AI Risk Threshold([5,9] to [4,7])
- BATTLE ROYALE!
- 6 different BR modes, 2 player, 4 player, 10 player
20 player, 40 player, and 100 player
- Two new Cards(Force Draw, Shield Card)
- Updated Cheat Card Mechanics(You can only hold one now)
- Bots can now use Cheat Cards
- Names can be changed in the Config.txt
- Added two new name categories(AI Models, Minecraft)
'''
global deck

deck = []
players = []

def main_menu():
    resetBotNames()
    print(header(version))
    print(format_row("[0]: 📖  Story Mode"))
    print(format_row("[1]: ♾️  Endless Mode"))
    print(format_row("[2]: 🤖  Watch Bots"))
    print(format_row("[3]: ⚔️  Battle Royale"))
    print(format_row("[4]: 😢  Quit"))
    selection = inputValidation([0, 1, 2, 3, 4])
    if selection == 0:
        main()
    elif selection == 1:
        endlessMode()
    elif selection == 2:
        endlessMode("bots")
    elif selection == 3:
        battleRoyale()
    elif selection == 4:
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
            checkBankruptcy(p, bet, turn, players)
        ###
        if mode == "player":
            if player.bankrupt == True:
                break
        preTurn(turn, players)
        print("Do you wish to stay at this Table?")
        print("[0] Yes")
        print("[1] No")
        selection = int(inputValidation([0, 1]))
        if selection == 0:
            createDeck(deck)
            dealCards(players, deck, mode)
            gameRound(bet, players, deck)
            turn += 1
        elif selection == 1:
            break
    if mode == "player":
        print("GAME OVER")
        print(f"Rounds Survived: {turn - 1}")
        print(f"Final Cashout: ${money_string(player.cash)}")
        print(f"FINAL SCORE: {(turn - 1) * player.cash}")
    input("Press Anything to Continue: ")
    main_menu()

def battleRoyale():
    print("Battle Royale!")
    print(format_row("[0]:  2 Player Duel"))
    print(format_row("[1]:  4 Player Skirmish"))
    print(format_row("[2]:  10 Player Mini Royale"))
    print(format_row("[3]:  20 Player Battle Royale"))
    print(format_row("[4]:  40 Player Mega Royale"))
    print(format_row("[5]:  100 Player Victory Royale"))
    print(format_row("[6]:  Return to Menu"))
    selection = inputValidation([0, 1, 2, 3, 4, 5])
    if selection == 0:
        initialBattleRoyalePlayers(1)
    elif selection == 1:
        initialBattleRoyalePlayers(3)
    elif selection == 2:
        initialBattleRoyalePlayers()
    elif selection == 3:
        initialBattleRoyalePlayers(19)
    elif selection == 4:
        initialBattleRoyalePlayers(39)
    elif selection == 5:
        initialBattleRoyalePlayers(99)
    elif selection == 6:
        return

    turn = 1

    player = players[0]

    place = 0

    while True:
        for p in players:
            checkHealth(p)
        players[:] = [p for p in players if p.health > 0]
        if player.health == 0:
            place = len(players) + 1
            break
        elif len(players) == 1:
            place = 1
            break
        preTurn(turn, players, "BR")
        createDeck(deck, len(players))
        dealCards(players, deck)
        gameRound(0, players, deck, "BR")
    print(f"Your place: {positions[place]}")
    input("Type anything to Continue")
    main_menu()

def get_ordinal(n):
  if 11 <= (n % 100) <= 13:
    suffix = "th"
  else:
    suffix = {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
  return f"{n}{suffix}"


# Generates 1st through 100th automatically (works for 40-player AND Mega Royale)
positions = {i: get_ordinal(i) for i in range(1, 101)}
        
        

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
            checkBankruptcy(p, bet, turn, players)
        ### 
        if player.bankrupt == True:
            break
        preTurn(turn, players)
        
        createDeck(deck)
        dealCards(players, deck)
        gameRound(bet, players, deck)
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

def initialBattleRoyalePlayers(length=9):
    global players
    players.clear()
    player = Player(input("Enter a Name: "))
    players = [player]
    for i in range(length):
        players.append(Bot(drawBotName()))
main_menu()





