import sys
from art import logo
from cards import *

print(logo)
print("Welcome to Blackjack!\n")

def check_win(player_hand, player_score, dealer_hand=None):
    print(f"Your hand is: {card_formatter(player_hand)}")
    print(f"Your current score is: {' or '.join(map(str, player_score))}")

    if 21 in player_score:
        print("You win!!")
        return False
    elif any(n < 21 for n in player_score):
        if dealer_hand:
            dealer_sc = calc_score(dealer_hand)
            print(f"Dealer's turn\nDealer's hand: {card_formatter(dealer_hand)}")
            print(f"Dealer's score is: {' or '.join(map(str, dealer_sc))}")
            while max(dealer_sc) < 17 or (17 in dealer_sc and min(dealer_sc) < 17):
                print("Dealer's hits")
                dealer_hand.append(get_card())
                dealer_sc = calc_score(dealer_hand)
                print(card_formatter(dealer_hand))
                print(f"Dealer's score is: {' or '.join(map(str, dealer_sc))}")


            dealer_valid_scores = [score for score in dealer_sc if score <= 21]
            dealer_sc = max(dealer_valid_scores) if dealer_valid_scores else min(dealer_sc)

            player_valid_scores = [score for score in player_score if score <= 21]
            player_sc = max(player_valid_scores) if player_valid_scores else min(player_score)

            if dealer_sc > 21:
                print(f'Dealer score is {dealer_sc}. Dealer loses, you win!!')
            elif dealer_sc > player_sc:
                print(f"Dealer score is: {dealer_sc}; Your score is: {player_sc}\nDealer wins!!!")
            elif dealer_sc == player_sc:
                print(f"Dealer score is: {dealer_sc}; Your score is: {player_sc} \nDraw")
            else:
                print(f"Dealer score is: {dealer_sc}; Your score is: {player_sc}\nYou win!!!")
            return False
        return True
    else:
        print("Game Over: you lose!")
        return False

player_hand = get_user_hand()
player_score = calc_score(player_hand)

dealer_hand = get_user_hand()
dealer_score = calc_score(dealer_hand)

playing = check_win(player_hand, player_score)

while playing:
    choice = input("\nIf you want one more card type 'hit' otherwise type 'pass': (h/p) ")

    if choice == "hit" or choice == "h":
        player_hand.append(get_card())
        player_score = calc_score(player_hand)
        playing = check_win(player_hand, player_score)

    elif choice == "pass" or choice == "p":
        playing = check_win(player_hand, player_score, dealer_hand)

    else:
        print("Sorry, command not recognised")