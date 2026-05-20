import random

draw_amount=0
attack=False
skip_turn=False

class Card:
    def __init__(self,card_name):
        self.cardName = card_name
        self.cardType = 'none'
        self.cardNumber = 'none'
        self.special = False
        for letters in self.cardName:
            for card_type in ['H', 'D', 'C', 'S','R','B']:
                if letters == card_type:
                    self.cardType = card_type
        for letters in self.cardName:
            for num in ['2','3','4','5','6','7','8','9','10','J','Q','K','A','j']:
                if letters == num:
                    self.cardNumber = num
                    break
        for num in ['2','3','4','7','J','A']:
            if self.cardNumber == num:
                self.special = True

    def __repr__(self):
        return self.cardName

    def __eq__(self, other):
        if isinstance(other, Card):
            return self.cardName == other.cardName
        return False


    def card_match(self,other):
        global draw_amount
        global attack
        global check
        global skip_turn
        matches = False
        if not attack:


            match self.cardType:
                case 'H':
                    if other.cardType == 'R':
                        matches=True
                case 'D':
                    if other.cardType == 'R':
                        matches=True
                case 'C':
                    if other.cardType == 'B':
                        matches=True
                case 'S':
                    if other.cardType == 'B':
                        matches=True
                case 'R':
                    if other.cardType=='H' or other.cardType == 'D':
                        matches=True
                case 'B':
                    if other.cardType == 'C' or other.cardType == 'S':
                        matches=True

            if self.cardType == other.cardType:
                matches = True

            match self.cardNumber:
                case '2':
                    if other.cardNumber=='2' or matches:
                        draw_amount += 2
                        attack = True
                        return True
                case '3':
                    if other.cardNumber == '3' or matches:
                        draw_amount += 3
                        attack = True
                        return True
                case 'J':
                    if other.cardNumber == 'J' or matches:
                        if self.cardType == 'R':
                            draw_amount += 10
                        else:
                            draw_amount += 5
                        attack = True
                        return True
                case '7':
                    if other.cardNumber == '7' or matches:
                        self.cardType=input("New theme from [H,D,C,S]: ")
                        return True
                case 'A':
                    if other.cardNumber == 'A' or matches:
                        skip_turn = True
                    return True
                case '4':
                    for num in ['2','3','4','J']:
                        if other.cardNumber == num or matches:
                            attack=False
                            draw_amount=0
                    return True


            if self.cardNumber == other.cardNumber or matches:
                return True

        elif attack:
            match self.cardNumber:
                case '2':
                    for num in ['2', '3', 'J']:
                        if other.cardNumber == num:
                            draw_amount+=2
                            return True
                case '3':
                    for num in ['2', '3', 'J']:
                        if other.cardNumber == num:
                            draw_amount+=3
                            return True
                case 'J':
                    for num in ['2', '3', 'J']:
                        if other.cardNumber == num:
                            if self.cardType=='R':
                                draw_amount+=10
                            else:
                                draw_amount+=5
                            return True
        else:
            return False



def display(current_card,player_hand):
    print("The current card is: " + current_card.cardName)
    print("Your hand: ")
    print(player_hand)

def draw_cards(card_deck,the_hand,amount):
    for i in range (amount):
        the_hand.append(card_deck.pop())


cardDeck = [Card('2H'), Card('3H'), Card('4H'), Card('5H'), Card('6H'), Card('7H'), Card('8H'), Card('9H'), Card('10H'),
            Card('jackHearts'), Card('QueenHearts'), Card('KingHearts'), Card('AceHearts'),
            Card('2D'), Card('3D'), Card('4D'), Card('5D'), Card('6D'), Card('7D'), Card('8D'), Card('9D'), Card('10D'),
            Card('jackDiamonds'), Card('QueenDiamonds'), Card('KingDiamonds'), Card('AceDiamonds'),
            Card('2C'), Card('3C'), Card('4C'), Card('5C'), Card('6C'), Card('7C'), Card('8C'), Card('9C'), Card('10C'),
            Card('jackClover'), Card('QueenClover'), Card('KingClover'), Card('AceClover'),
            Card('2S'), Card('3S'), Card('4S'), Card('5S'), Card('6S'), Card('7S'), Card('8S'), Card('9S'), Card('10S'),
            Card('jackSpades'), Card('QueenSpades'), Card('KingSpades'), Card('AceSpades'),
            Card('RedJoker'), Card('BlackJoker')]
random.shuffle(cardDeck)

#Distributing cards
playerHand=[Card('7H')]
computerHand=[]
cardDeck.remove(Card('7H'))
for card in cardDeck:
    if len(playerHand)<4:
        playerHand.append(card)
        cardDeck.remove(card)
for card in cardDeck:
    if len(computerHand)<5:
        computerHand.append(card)
        cardDeck.remove(card)

currentCardPlayed=cardDeck.pop()
computerCardPlayed=False
cardsPlayed=[currentCardPlayed]
error=False

#Main loop:
while playerHand!=[] and computerHand!=[]:
    skip_count = 0
    display(currentCardPlayed,playerHand)
    playerInput=Card(input('Play card: '))

    if playerInput.cardName=='draw' and not skip_turn:
        if not attack:
            draw_cards(cardDeck, playerHand, 1)
        else:
            attack = False
            draw_cards(cardDeck, playerHand, draw_amount)
            draw_amount = 0
    elif playerInput.card_match(currentCardPlayed) and not skip_turn:
        currentCardPlayed = playerInput
        cardsPlayed.append(currentCardPlayed)
        playerHand.remove(playerInput)
    else:
        if skip_turn:
            break
        error=True
        print('Invalid input.')
    if skip_turn:
        skip_count += 1
    if skip_count > 1:
        skip_turn = False

    if not error and not skip_turn:
        for card in computerHand:
            if card.card_match(currentCardPlayed):
                currentCardPlayed=card
                cardsPlayed.append(currentCardPlayed)
                computerHand.remove(card)
                computerCardPlayed=True
                break
        if not computerCardPlayed:
            if not attack:
                draw_cards(cardDeck, computerHand, 1)
            else:
                attack = False
                draw_cards(cardDeck, computerHand, draw_amount)
                draw_amount=0
    computerCardPlayed=False
    error=False
    if skip_turn:
        skip_count += 1
    if skip_count > 1:
        skip_turn = False
    if not cardDeck:
        for i in range(len(cardsPlayed)):
            cardDeck.append(cardsPlayed.pop())
        random.shuffle(cardDeck)
        cardsPlayed.append(currentCardPlayed)
        cardDeck.remove(currentCardPlayed)

if not playerHand:
    print("You win!")
else:
    print("You lose!")