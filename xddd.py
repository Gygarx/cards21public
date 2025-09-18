import random, os

base_cards = [
    "A","2","3","4","5","6","7","8","9","⑽","J","Q","K"
]

base_deck = []

for card in base_cards:
    base_deck.append("♦"+card)
    base_deck.append("♣"+card)
    base_deck.append("♥"+card)
    base_deck.append("♠"+card)




def start():
    os.system("cls")
    global playing_deck
    playing_deck = base_deck

    player = []
    casino = []
    
    pull(casino)
    pull(casino)

    show([casino[0],"??"])

    pull(player)
    pull(player)

    
    

    gameon = True
    while gameon:
        os.system("cls")
        show([casino[0],"??"])
        print("________________________________")
        show(player)
        if input("Want a card? [Y/N]") == "y":
            pull(player)
            print(player)
            if check(player) > 21:
                gameon = False
                os.system("cls")
                show(casino)
                show(player)
                print("Player lost")
                input("press enter")
                start()
                return
        else:
            os.system("cls")
            show(casino)
            show(player)
            if check(casino) > check(player):
                gameon = False
                os.system("cls")
                show(casino)
                show(player)
                print("Dealer wins!")
                input("Press [enter] for next game to start!")
                start()
                return
            if check(casino) < 17:
                pull(casino)
            elif check(casino) < check(player):
                gameon = False
                os.system("cls")
                show(casino)
                show(player)
                print("Player wins!")
                input("Press [enter] for next game to start!")

def pull(who):
    index = random.randint(0,len(playing_deck) -1)
    who.append(playing_deck[index])
    playing_deck.pop(index)

def show(cList):
    for card in cList:
        print(f"┌─────┐",end="")
    print("")
    for card in cList:
        print(f"│{card[0]}    │",end="")
    print("")
    for card in cList:
        print(f"│{card[1]}    │",end="")
    print("")
    for card in cList:
        print(f"│     │",end="")
    print("")
    for card in cList:
        print(f"└─────┘",end="")
    print("")
    
def check(cList):
    counter = 0
    for card in cList:
        if card[1] == "J" or card[1] == "Q" or card[1] == "K":
            counter += 10
            continue
        elif counter == 10 and card[1] == "A":
            counter += 11
            continue
        elif card[1] == "⑽":
            counter += 10
            continue
        elif card[1] == "A":
            counter += 1
            continue
        else: 
            counter += int(card[1])
            continue
        
        
    return counter

            
start()
