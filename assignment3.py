import random
from typing import Dict, List, Tuple, Optional


def create_deck() -> Dict[str, List[str]]:
    """
    Returns a deck of the game of Clue.

    >>> deck = create_deck()
    >>> deck
    {suspects: ["Miss Scarlet", "Colonel Mustard", "Mrs. White", "Mr. Green", "Mrs. Peacock", "Professor Plum"],
    weapons: ["Candlestick", "Dagger", "Lead Pipe", "Revolver", "Rope", "Wrench"],
    rooms: ["Hall", "Lounge", "Dining Room", "Kitchen", "Ballroom", "Conservatory", "Billiard Room", "Library", "Study"]}
    """
    return {
        "suspects": ["Miss Scarlet", "Colonel Mustard", "Mrs. White", "Mr. Green", "Mrs. Peacock", "Professor Plum"],
        "weapons": ["Candlestick", "Dagger", "Lead Pipe", "Revolver", "Rope", "Wrench"],
        "rooms": ["Hall", "Lounge", "Dining Room", "Kitchen", "Ballroom", "Conservatory", "Billiard Room", "Library",
                  "Study"]
    }


def select_solution(deck: Dict[str, List[str]]) -> Dict[str, str]:
    """
    Receives the playing deck and returns a dictionary of a randomly selected solution
    containing one suspect, one weapon, and one room. Returns the selected solution to the game.

    >>> solution = select_solution(deck)
    >>> solution
    {'Miss Scarlet', 'rope', 'library'}    
    """
    solution = {
        "suspect": random.choice(deck["suspects"]),
        "weapon": random.choice(deck["weapons"]),
        "room": random.choice(deck["rooms"])
    }
    # print(solution)
    return solution


def deal_cards(deck: Dict[str, List[str]], solution: Dict[str, str]) -> Tuple[List[str], List[str]]:
    """
    Receives the dictionary of deck of cards and the dictionary of the solutions and deals
    the remaining cards to the player and computer. Function returns two tuples, the player
    computer hands.

    >>> player_hand, computer_hand = deal_cards(deck, solution)
    >>> player_hand
    ['Colonel Mustard', 'Conservatory', 'Library', 'Study', 'Candlestick', 'Billiard Room', 'Miss Scarlet', 'Mrs. Peacock', 'Professor Plum']
    >>> computer_hand
    ['Dagger', 'Ballroom', 'Mrs. White', 'Hall', 'Lounge', 'Revolver', 'Kitchen', 'Rope', 'Lead Pipe']
    """
    remaining_cards = []
    for category in deck:
        for item in deck[category]:
            if item != solution[category[:-1]]:
                remaining_cards.append(item)

    # remaining_cards.extend([item for item in deck[category] if item != solution[category[:-1]]])

    # random.shuffle(remaining_cards)
    # print(len(remaining_cards))
    player_hand = []
    computer_hand = []
    for i in range(len(remaining_cards)):
        random_card = random.choice(remaining_cards)
        if i % 2 == 0:
            player_hand.append(random_card)
        else:
            computer_hand.append(random_card)
        remaining_cards.remove(random_card)

    # print(player_hand)
    # print(computer_hand)
    # player_hand = remaining_cards[::2]
    # computer_hand = remaining_cards[1::2]
    return player_hand, computer_hand


def make_accusation(suspect: str, weapon: str, room: str, solution: Dict[str, str]) -> bool:
    """
    Receives the suspect, weapon, room, and solution and returns a boolean of whether
    the accusation was correct.

    >>> solution = {'suspect': 'Miss Scarlet', 'weapon': 'Rope', 'room': 'Hall'}
    >>> make_accusation('Miss Scarlet', 'Rope', 'Hall', solution)
    True
    >>> make_accusation('Colonel Mustard', 'Rope', 'Hall', solution)
    False
    >>> make_accusation('Miss Scarlet', 'Candlestick', 'Hall', solution)
    False
    >>> make_accusation('Miss Scarlet', 'Rope', 'Library', solution)
    False
    """
    return solution == {"suspect": suspect, "weapon": weapon, "room": room}


def handle_suggestion(suggestion: Tuple[str, str, str], computer_hand: List[str]) -> Optional[str]:
    """
    Receives a players suggestion and the computer's hand and checks if the computer can
    disprove the player's suggestion (i.e., has any of the cards). If it can, it returns a card to
    show. If it can't, it does not return anything.

    >>> card_shown = handle_suggestion(('Miss Scarlet', 'Rope', 'Hall'), ['Colonel Mustard', 'Miss Scarlet', 'Wrench'])
    The computer shows a card: Miss Scarlet
    >>> card_shown
    'Miss Scarlet'
    >>> card_shown = handle_suggestion(('Miss Scarlet', 'Rope', 'Hall'), ['Colonel Mustard', 'Wrench', 'Hall'])
    The computer shows a card: Hall
    >>> card_shown   
    'Hall'
    >>> card_shown = handle_suggestion(('Miss Scarlet', 'Rope', 'Hall'), ['Colonel Mustard', 'Wrench', 'Kitchen'])
    >>> card_shown
    """
    matches = []
    for card in suggestion:
        if card in computer_hand:
            matches.append(card)
    if matches:
        shown_card = random.choice(matches)
        # print("The computer shows a card:",shown_card)
        return shown_card
    return None


def get_player_input(deck: Dict[str, List[str]], player_hand: List[str]) -> Tuple[str, Optional[Tuple[str, str, str]]]:
    """
    Receives the deck and the player's hand, and asks the player whether they would like to
    make a suggestion(S), accusation(A), or pass(P). Returns player's choice and the suggestion
    or accusation if those were selected. If the input is invalid, it calls this function again
    to get valid input.

    >>> play_input = get_player_input(deck, player_hand)
    Your hand: ['Colonel Mustard', 'Conservatory', 'Library', 'Study', 'Candlestick', 'Billiard Room', 'Miss Scarlet', 'Mrs. Peacock', 'Professor Plum']

    Options:
    Suspects: ['Miss Scarlet', 'Colonel Mustard', 'Mrs. White', 'Mr. Green', 'Mrs. Peacock', 'Professor Plum']
    Weapons: ['Candlestick', 'Dagger', 'Lead Pipe', 'Revolver', 'Rope', 'Wrench']
    Rooms: ['Hall', 'Lounge', 'Dining Room', 'Kitchen', 'Ballroom', 'Conservatory', 'Billiard Room', 'Library', 'Study']

    Suggestion (S), Accusation (A), or Pass (P)? S
    Suspect: Mrs. white
    Weapon: Revolver
    Room: Kitchen
    >>> play_input
    ("S",("Mrs. White", "Kitchen, "Revolver"))


    >>> play_input = get_player_input(deck, player_hand)
    Your hand: ['Colonel Mustard', 'Conservatory', 'Library', 'Study', 'Candlestick', 'Billiard Room', 'Miss Scarlet', 'Mrs. Peacock', 'Professor Plum']

    Options:
    Suspects: ['Miss Scarlet', 'Colonel Mustard', 'Mrs. White', 'Mr. Green', 'Mrs. Peacock', 'Professor Plum']
    Weapons: ['Candlestick', 'Dagger', 'Lead Pipe', 'Revolver', 'Rope', 'Wrench']
    Rooms: ['Hall', 'Lounge', 'Dining Room', 'Kitchen', 'Ballroom', 'Conservatory', 'Billiard Room', 'Library', 'Study']

    Suggestion (S), Accusation (A), or Pass (P)? P
    >>> play_input
    ("P")
    """
    print("Your hand:", player_hand)
    print("")
    print("Options:")
    print("Suspects:", deck['suspects'])
    print("Weapons:", deck['weapons'])
    print("Rooms:", deck['rooms'])
    print("")

    choice = input("Suggestion (S), Accusation (A), or Pass (P)? ").strip().upper()
    if choice not in ("S", "A", "P"):
        return get_player_input(deck, player_hand)
    if choice == "P":
        return ("P", None)

    valid_guess = False
    while not valid_guess:
        suspect = input("Suspect: ").strip().title()
        weapon = input("Weapon: ").strip().title()
        room = input("Room: ").strip().title()
        if suspect in deck['suspects'] and weapon in deck['weapons'] and room in deck['rooms']:
            valid_guess = True
        else:
            print("You entered something incorrectly! Try again.")

    return (choice, (suspect, weapon, room))


def computer_turn(deck: Dict[str, List[str]], computer_hand: List[str], known_cards: List[str]) -> Tuple[
    str, Optional[Tuple[str, str, str]]]:
    """
    Receives the deck, computer's hand, and  list of known cards by the computer, and simulates the
    computer's turn by prioritizing suggestions, making an accusation only when certain, and
    passing if there are not other options. Returns the computer's "choice" and the suspect,
    weapon, and room for suggestions or accusations.

    >>> computer = computer_turn(deck, computer_hand, known_cards)
    The computer suggests Mrs. Peacock with the candlestick in the study 
    >>> computer
    ("S", ("Mrs. Peacock", "candlestick", "study"))
    """
    unknown_suspects = []
    unknown_weapons = []
    unknown_rooms = []

    for s in deck['suspects']:
        if s not in known_cards:
            unknown_suspects.append(s)

    for w in deck['weapons']:
        if w not in known_cards:
            unknown_weapons.append(w)

    for r in deck['rooms']:
        if r not in known_cards:
            unknown_rooms.append(r)

    # unknown_suspects = [s for s in deck["suspects"] if s not in known_cards]
    # unknown_weapons = [w for w in deck["weapons"] if w not in known_cards]
    # unknown_rooms = [r for r in deck["rooms"] if r not in known_cards]

    if len(unknown_suspects) == 1 and len(unknown_weapons) == 1 and len(unknown_rooms) == 1:
        accusation = (unknown_suspects[0], unknown_weapons[0], unknown_rooms[0])
        print("The computer accuses", accusation[0], "with the", accusation[1], "in the " + accusation[2] + ".")
        return ("A", accusation)

    suspect = random.choice(unknown_suspects)
    weapon = random.choice(unknown_weapons)
    room = random.choice(unknown_rooms)
    print("The computer suggests", suspect, "with the", weapon, "in the " + room + ".")
    return ("S", (suspect, weapon, room))


def play_game() -> None:
    """
    Function plays the game. Creates the initial deck, solution, and player and computer hands.
    Keeps the player and computer turns going (the player always starts first). Determines when
    the player or computer have won and ends the game.
    """
    deck = create_deck()
    solution = select_solution(deck)
    player_hand, computer_hand = deal_cards(deck, solution)
    known_cards = []
    for card in computer_hand:
        known_cards.append(card)

    while True:
        print("")
        print("Player Turn:")
        player_choice, guess = get_player_input(deck, player_hand)

        if player_choice == "A":
            if make_accusation(guess[0], guess[1], guess[2], solution):
                print("You win! Correct accusation!")
                break
            else:
                print("Wrong accusation. You lose!")
                break

        elif player_choice == "S":
            card = handle_suggestion(guess, computer_hand)
            if card:
                print("Computer shows you:", card)
            else:
                print("None of your suggestions are in the computer hand.")

        # COMPUTER TURN STUFF BELOW

        print("")
        print("Computer Turn:")
        comp_choice, comp_guess = computer_turn(deck, computer_hand, known_cards)

        if comp_choice == "A":
            if make_accusation(comp_guess[0], comp_guess[1], comp_guess[2], solution):
                print("Computer wins! Correct accusation!")
                break
            else:
                print("Computer made a wrong accusation. You win!")
                break

        elif comp_choice == "S":
            player_hand_contains_card_from_comp_guess = False
            for card in comp_guess:
                if card in player_hand:
                    player_hand_contains_card_from_comp_guess = True
                    show_card = ""
                    valid_card_shown = False
                    while not valid_card_shown:
                        show_card = input("Which card would you like to show the computer?: ").strip().title()
                        if show_card not in player_hand:
                            print("That card is not in your hand or you entered something wrong! Try again!")
                        elif show_card not in comp_guess:
                            print("The computer did not suggest that card! Try again!")
                        else:
                            valid_card_shown = True
                    print("You show the computer:", show_card)
                    known_cards.append(card)
                    break
            if not player_hand_contains_card_from_comp_guess:
                print("Your hand does not contain any of the cards from the computer's suggestion!")


play_game()
