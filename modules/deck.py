from .card import Card

class Bingo:
    """Represents a deck of Bingo Cards"""

    def __init__(self, times: int):
        """
        Create an array with Card objects
        usage example: 
        bingo = Bingo(10)
        for card in bingo.deck:
            # here you can do something with the current card
        """
        self.times = times

        array_deck = []
        for i in range(self.times):
            array_deck.append(Card(i))

        self._deck = array_deck
        
    @property
    def times(self):
        return self._times

    @times.setter
    def times(self, n):
        """avoids negative numbers and not numeric values for times property"""
        try:
            n = int(n)
            if n < 1:
                raise ValueError("Invalid value, value must be greater than 0")
        except (ValueError, TypeError):
            raise
        else:
            self._times = n

    @property
    def deck(self):
        for i in self._deck:
            yield i
