def find_best_game(games):
    def ev(game):
        return sum(prob * reward for prob, reward in game.outcomes)
    return max(games, key=ev).name
from collections import namedtuple
Game = namedtuple("Game", ["name", "outcomes"])

g1 = Game("Breakeven Steven", ((0.5, 20), (0.5, -20)))
g2 = Game("Go big or go home", ((0.99, -10), (0.01, 980)))

print(find_best_game((g1, g2)))  