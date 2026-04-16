import random

suits = ['♥', '♦', '♣', '♠']
ranges = ['Ace', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'Jack', 'Queen', 'King']
deck = [(r, s) for s in suits for r in ranges]

random.shuffle(deck)

def get_user_hand():
    return [deck.pop(), deck.pop()]

def get_card():
    return deck.pop()

def card_formatter(cards):
    return ' '.join(f"[{suit}{rank if rank.isdigit() else rank[0]}]" for rank, suit in cards)

def calc_score(cards):
    base = 0
    aces = 0

    for rank, suit in cards:
        if rank == 'Ace':
            aces += 1
            base += 1
        elif rank in ['Jack', 'Queen', 'King']:
            base += 10
        else:
            base += int(rank)

    totals = [base + 10 * i for i in range(aces + 1)]
    valid_totals = [total for total in totals if total <= 21]

    return valid_totals if valid_totals else totals
