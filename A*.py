import json
import heapq
import itertools

'''
BELOW IS JUST TEST DATA TO GET SOME VALUES SO TAKE THIS OUT AND REPLACE WITH  REAL GAME DATA
'''
RATES = {
    "Hay": 10.0, "Wood": 8.0, "Carrot": 6.0, "Pumpkin": 5.0,
    "Cactus": 4.0, "Weird_Substance": 0.5, "Gold": 0.5, "Bone": 2.0,
}

BOOSTS = {"Speed": 0.25}


# Prerequisites: unlock -> {required unlock: minimum level}. Empty = none known.
# Example: {"Leaderboard": {"Senses": 1}}
PREREQS = {}

GOAL = "Leaderboard"


'''The Following help build things up for the algorithm'''
'''These two functions help keep track of what we can buy and what we already bought'''
#this function makes sure that we can buy the next needed node
def can_afford(inventory, cost):
    for item, needed in cost.items():
        have = inventory.get(item,0)
        if have < needed:
            return False

    return True

#this function is what actually buys the node
def buy(inventory, cost):
    new_inventory = inventory.copy()
    for item, needed in cost.items():
        new_inventory[item] = new_inventory.get(item, 0) - needed

    return new_inventory


'''This function looks at the next cost item'''
def next_cost(unlocks, levels, name):
    owned = levels.get(name,0)
    total = len(unlocks[name])

    if owned >= total:
        return None

    return unlocks[name][owned]


'''The Following here gets our moves'''
def get_moves(unlocks, levels, inventory):
    """Purchases affordable RIGHT NOW (we are greedy)"""
    moves = []
    for name in unlocks:
        cost = next_cost(unlocks, levels, name)
        if cost is None:
            continue
        if can_afford(inventory, cost):
            moves.append((name, cost))
    return moves


def prereqs_met(levels, name):
    for req, min_level in PREREQS.get(name, {}).items():
        if levels.get(req, 0) < min_level:
            return False
    return True


def relevant_unlocks(unlocks):
    """Only search unlocks that matter: the goal, its prereqs, and rate boosts."""
    keep = set(BOOSTS) | {GOAL}
    stack = [GOAL]
    while stack:
        n = stack.pop()
        for req in PREREQS.get(n, {}):
            if req not in keep:
                keep.add(req)
            stack.append(req)
    return [n for n in unlocks if n in keep]


def get_available(unlocks, levels, names):
    """Purchases possible after farming (prereqs met, level remaining)."""
    moves = []
    for name in names:
        cost = next_cost(unlocks, levels, name)
        if cost is not None and prereqs_met(levels, name):
            moves.append((name, cost))
    return moves



def rate(item, levels):
    mult = 1 + sum(BOOSTS.get(n, 0) * lvl for n, lvl in levels.items())
    return RATES.get(item, 0) * mult


def time_to_afford(inventory, cost, levels):
    #Seconds of farming (one item type at a time) to cover the shortfall.
    total = 0.0
    for item, need in cost.items():
        short = need - inventory.get(item, 0)
        if short > 0:
            r = rate(item, levels)
            if r <= 0:
                return None
            total += short / r
    return total


def max_rate(item, unlocks):
    best = 1 + sum(BOOSTS.get(n, 0) * len(unlocks[n]) for n in BOOSTS if n in unlocks)
    return RATES.get(item, 0) * best

#this is our acutal runtime for the algorithm
def heuristic(unlocks, levels, inventory):
    #Optimistic time left: goal shortfall at the BEST possible rates
    cost = next_cost(unlocks, levels, GOAL)
    if cost is None:
        return 0.0
    total = 0.0
    for item, need in cost.items():
        short = need - inventory.get(item, 0)
        if short > 0:
            r = max_rate(item, unlocks)
            if r <= 0:
                return float("inf")
            total += short / r
    return total


'''Algoritm time '''

def level_key(levels):
    return tuple(sorted(levels.items()))


def apply_move(levels, inventory, name, cost):
    """Farm up to the cost, then buy. Returns (new_levels, new_inventory)."""
    inv = dict(inventory)
    for item, need in cost.items():
        inv[item] = max(inv.get(item, 0), need)
    new_inv = buy(inv, cost)
    new_levels = dict(levels)
    new_levels[name] = new_levels.get(name, 0) + 1
    return new_levels, new_inv


def a_star(unlocks, start_levels=None, start_inventory=None, max_expansions=200000):
    start_levels = start_levels or {}
    start_inventory = start_inventory or {}
    names = relevant_unlocks(unlocks)

    counter = itertools.count()  # tie-breaker so heapq never compares dicts
    h0 = heuristic(unlocks, start_levels, start_inventory)
    heap = [(h0, next(counter), 0.0, start_levels, start_inventory, [])]
    best_g = {}
    expansions = 0

    while heap and expansions < max_expansions:
        f, _, g, levels, inv, path = heapq.heappop(heap)

        if levels.get(GOAL, 0) >= 1:
            return g, path

        key = level_key(levels)
        if key in best_g and best_g[key] <= g:
            continue
        best_g[key] = g
        expansions += 1

        for name, cost in get_available(unlocks, levels, names):
            wait = time_to_afford(inv, cost, levels)
            if wait is None:
                continue
            new_levels, new_inv = apply_move(levels, inv, name, cost)
            new_g = g + wait
            new_path = path + [(name, new_levels[name], round(wait, 1))]
            h = heuristic(unlocks, new_levels, new_inv)
            heapq.heappush(
                heap, (new_g + h, next(counter), new_g, new_levels, new_inv, new_path)
            )

    return None


'''Test cases'''
def main():
    with open("unlocks.json") as data:
        unlocks = json.load(data)



    print("Results:")
    result = a_star(unlocks)
    if result is None:
        print("No path found")
    else:
        total, path = result
        print("Total time (sec):", round(total, 1))
        for step in path:
            print("  buy", step[0], "level", step[1], "after", step[2], "sec of farming")


if __name__ == "__main__":
    main()
