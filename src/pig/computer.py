"""Computer players for Pig."""

from pig.game import PigGame


class HoldAt:
    """A computer player that rolls until it reaches a limit or holding wins."""

    def __init__(self, limit: int = 20) -> None:
        self.limit = limit

    def wants_to_roll(self, game: PigGame) -> bool:
        """Return True if the computer player wants to roll again."""
        reached_the_limit = game.turn_total >= self.limit
        holding_wins = game.scores[game.player] + game.turn_total >= game.goal
        return not (reached_the_limit or holding_wins)


def play_turn(game: PigGame, strategy: HoldAt) -> list[int]:
    """Play the current player's turn and return the values rolled."""
    current_player = game.player
    rolled_values = []

    while game.player == current_player and strategy.wants_to_roll(game):
        rolled_values.append(game.roll())

    if game.player == current_player:
        game.hold()

    return rolled_values
