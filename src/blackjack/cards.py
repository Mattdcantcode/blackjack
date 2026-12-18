def build_shoe(num_decks: int) -> list[int]:
    """Return an unshuffled list of card values for num_decks"""
    shoe = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10] * 4
    return shoe * num_decks
