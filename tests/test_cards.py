from blackjack.cards import build_shoe


def test_single_deck_has_52_cards():
    """Check function build_shoe has 52 cards in a single deck"""
    shoe = build_shoe(1)
    assert len(shoe) == 52

def test_six_decks_have_312_cards():
    """Check function build_shoe has 312 cards in six decks"""
    shoe = build_shoe(6)
    assert len(shoe) == 312

def test__single_deck_has_4_aces_and_16_tens():
    """Check function build_shoe has 4 aces and 16 tens in a single deck"""
    shoe = build_shoe(1)
    assert shoe.count(1) == 4 and shoe.count(10) == 16#
    