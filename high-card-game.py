# Capstone Project: High Card Game

# Import random module to shuffle the deck
import random

# Create lists for the suits and ranks in a standard deck of cards.
suits = ["hearts", "diamonds", "spades", "clubs"]
ranks = ["ace", "two", "three", "four", "five",
         "six", "seven", "eight", "nine", "ten",
         "jack", "queen", "king"]

# Create an empty deck list.
deck = []


def create_deck(deck):
    '''
    Creates a standard 52-card deck using the suits and ranks lists.
    The deck is then shuffled and returned.
    '''
    # Loop through every suit and rank combination.
    for suit in suits:
        for rank in ranks:
            deck.append((suit, rank))

    # Randomly shuffle the deck.
    random.shuffle(deck)

    return deck


# Create a dictionary that assigns a numerical value to each rank.
card_assignment = {
    "two": 2,
    "three": 3,
    "four": 4,
    "five": 5,
    "six": 6,
    "seven": 7,
    "eight": 8,
    "nine": 9,
    "ten": 10,
    "jack": 11,
    "queen": 12,
    "king": 13,
    "ace": 14
}


def get_card_value(card):
    '''
    Takes a card tuple and returns the numerical value
    associated with that card's rank.
    '''
    rank = card[1]
    return card_assignment[rank]


def play_high_card(deck):
    '''
    Runs the main game loop.

    The player and dealer each draw one card per round.
    The higher card wins the round and earns a point.
    The first player to reach five points wins the game.
    '''
    # Create score counters.
    player_score = 0
    dealer_score = 0

    # Continue playing while there are enough cards
    # and neither player has reached five points.
    while len(deck) >= 2 and player_score < 5 and dealer_score < 5:

        input("Press Enter to draw a card...")

        # Deal one card to the player and dealer.
        player_card = deck.pop()
        dealer_card = deck.pop()

        # Display the cards drawn.
        print(f"\nYou drew: {player_card[1]} of {player_card[0]}")
        print(f"Dealer drew: {dealer_card[1]} of {dealer_card[0]}")

        # Convert card ranks into numerical values.
        player_value = get_card_value(player_card)
        dealer_value = get_card_value(dealer_card)

        # Determine the winner of the round.
        if player_value > dealer_value:
            print("You win this round!")
            player_score += 1

        elif dealer_value > player_value:
            print("Dealer wins this round!")
            dealer_score += 1

        else:
            print("This round is a draw!")

        # Display the current score.
        print(f"Score: You {player_score} - {dealer_score} Dealer\n")

    # Determine the overall winner.
    if player_score > dealer_score:
        print("Congratulations! You win the game!")

    elif dealer_score > player_score:
        print("Dealer wins the game!")

    else:
        print("The game ends in a draw!")


# Create and shuffle the deck.
create_deck(deck)

# Start the game.
play_high_card(deck)
