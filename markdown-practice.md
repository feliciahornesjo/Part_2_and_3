# The dice example

## What it does

The program simulates rolling the five dices. Each die generates a random number between 1 and 6. The program displays the result of each die and calculates the total sum. Every time the program runs the dice can generate different results.

The program contains two classes:
- `Die`: Creates one die. The `roll()` method rolls the die and gives a random number between 1 and 6.
- `Hand`: Creates five dices. The `roll()` method rolls all the dice, and the `total()` method adds all the results together

The program starts in `__main__.py`, where the `main()` function creates a `Hand`, rolls the dice and prints the results.

Source files:
- [dice.py](src/dice/dice.py)
- [__main__.py](src/dice/__main__.py)



## The code

One method I find interesting is `roll()` in the `Die` class.

```python
def roll(self) -> int:
    self.value = self._rng.randint(1, self.sides)
    return self.value
```

This method rolls the die and gives a random number between 1 and the number of sides. It also saves the result in `self.value`.

The die gets its random generator when it is created. In the tests `FixedRandom` is used instead of a normal random generator. This makes it possible to control the result of the dice roll. For example the test can make sure that the result is always 4. This makes the tests easier and more reliable.

## Measurements

| Method | Cyclomatic complexity | Cognitive complexity |
|:---|---:|---:|
| `Die.__init__` | 3 | 2 |
| `Die.roll` | 1 | 0 |
| `Hand.__init__` | 3 | 1 |
| `Hand.roll` | 2 | 0 |
| `Hand.total` | 3 | 1 |

I ran `uv run poe metrics` to measure the complexity of the code. The results show that all methods have low complexity, which means the code is quite simple to follow.

## Test coverage

The image below shows the test coverage for the dice code.

The report shows 100% test coverage. All 19 statements were run during testing, and no lines were missed.


![Test coverage report](./img/coverage.png)

*Figure 1. Test coverage report for dice.py.*

## Diagrams

```mermaid
classDiagram
    class Die {
        +int sides
        +int value
        -Random _rng
        +__init__(sides, rng)
        +roll() int
    }

    class Hand {
        +list dice
        +__init__(count, rng)
        +roll() list
        +total() int
    }

    Hand "1" *-- "0..*" Die : contains
```

### Flowchart

```mermaid
graph TD
    A[Start] --> B[main]
    B --> C[Create Hand]
    C --> D[Roll all dice]
    D --> E[Store dice values]
    E --> F[Calculate total]
    F --> G[Print results and total]
    G --> H[End]