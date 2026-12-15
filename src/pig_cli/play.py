"""Pig in the terminal, you against the computer.

Written the quick way: it works, it has no tests, and it is hard to test.
"""

import random
import time
from collections.abc import Callable

GOAL = 100
COMPUTER_HOLDS_AT = 20


def is_hold(answer: str) -> bool:
    """True if the answer means hold: h, in either case. Any other answer rolls."""
    return answer.strip().lower() == "h"


def roll_die() -> int:
    """Roll a six-sided die."""
    return random.randint(1, 6)


def computer_wants_to_roll(score: int, turn_total: int) -> bool:
    """Return whether the computer should roll again."""
    return turn_total < COMPUTER_HOLDS_AT and score + turn_total < GOAL


def human_turn(
    score: int,
    roll: Callable[[], int] = roll_die,
    say: Callable[[str], None] = print,
    ask: Callable[[str], str] = input,
) -> int:
    """Play the human turn and return the updated score."""
    turn_total = 0
    while True:
        answer = ask(f"Your turn total is {turn_total}. Roll or hold? [r/h] ")
        if is_hold(answer):
            score += turn_total
            say(f"You hold. Your score is {score}.")
            return score
        value = roll()
        if value == 1:
            say("You rolled a 1 and lose your turn total.")
            return score
        turn_total += value
        say(f"You rolled a {value}.")


def computer_turn(
    score: int,
    roll: Callable[[], int] = roll_die,
    pause: float = 0.5,
    say: Callable[[str], None] = print,
) -> int:
    """Play the computer turn and return the updated score."""
    turn_total = 0
    while computer_wants_to_roll(score, turn_total):
        time.sleep(pause)  # so that you can follow what the computer does
        value = roll()
        if value == 1:
            say("The computer rolled a 1 and loses its turn total.")
            return score
        turn_total += value
        say(f"The computer rolled a {value}.")
    score += turn_total
    say(f"The computer holds. Its score is {score}.")
    return score


def play(
    roll: Callable[[], int] = roll_die,
    pause: float = 0.5,
    say: Callable[[str], None] = print,
    ask: Callable[[str], str] = input,
) -> str:
    """Play the game and return the winner."""
    you = 0
    computer = 0
    say(f"Pig: the first to {GOAL} wins. A 1 loses your turn total.")
    while True:
        you = human_turn(you, roll, say, ask)
        if you >= GOAL:
            say("You win!")
            return "you"
        computer = computer_turn(computer, roll, pause, say)
        if computer >= GOAL:
            say("The computer wins.")
            return "computer"
        say(f"You have {you}, the computer {computer}.")


def main():
    while True:
        play()
        if input("Play again? [y/n] ") != "y":
            print("Bye!")
            return
