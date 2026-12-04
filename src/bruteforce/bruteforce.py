'''
    Author - Caelum Pitts
    Date - 11/20/26
    Purpose - Brute Force solving algorithm
'''
from treebrute import *
from tablesbrute import *
import time

TIME_LIMIT = 3600     # force quit after one hour and give best result so far

# For every resource:
#   (table when trees are NOT unlocked,
#    table when trees ARE unlocked,
#    upgrade you must own before you can farm it (None = always farmable),
#    upgrade whose level sets the yield multiplier,
#    number added to that level to get crop_level)

FARMING = {
    items.Hay: (HAY, HAY, None, "Grass Yield", 1),
    items.Wood: (WOOD_BUSHES, WOOD_TREES, "Plant", "Trees", 0),
    items.Carrot: (CARROTS_NO_TREES, CARROTS_TREES, "Carrots", "Carrots", 0),
    items.Pumpkin: (PUMPKINS, PUMPKINS, "Pumpkins", "Pumpkins", 0),
    items.Cactus: (CACTUS, CACTUS, "Cactus", "Cactus", 0),
    items.Bone: (BONES, BONES, "Dinosaurs", "Dinosaurs", 0),
    items.Gold: (GOLD, GOLD, "Mazes", "Mazes", 0),
}

PARENT = {}

def record_parents(node):
    for child in node.children:
        PARENT[child.data] = node.data
        record_parents(child)

record_parents(root)

# crops/sec for every resource, given `lv` = {upgrade name: level}.
# a resource that cannot be farmed yet gets 0.
def farm_rates(lv):
    speed = lv["Drone Speed"]
    size = lv["Expand Farm Size"]
    trees_unlocked = lv["Trees"] >= 1

    rates = {}
    for res, (no_trees, with_trees, unlock, boost, offset) in FARMING.items():
        if unlock is not None and lv.get(unlock, 0) < 1:
            rates[res] = 0.0                                  # not unlocked yet
            continue
        table = with_trees if trees_unlocked else no_trees
        crop_level = max(lv.get(boost, 0) + offset, 1)
        rates[res] = table[size][speed] * 2 ** (crop_level - 1)

    # Weird Substance is made at half the rate of wood
    rates[items.Weird_Substance] = rates[items.Wood] / 2
    return rates

# Seconds of farming needed to pay `cost` (a dict like {Wood: 50, Carrot: 50}).
# Returns None if some needed resource cannot be farmed (rate is 0).
def purchase_time(cost, rates):
    seconds = 0.0
    for res, amount in cost.items():
        if rates[res] <= 0:
            return None
        seconds += amount / rates[res]
    return round(seconds, 4)

# everything that speeds up farming or is needed to reach Pumpkins. The list order is the order of the state tuple.
MAIN_NODES = [node_b, node_c, node_d, node_e, node_f, node_h, node_k]
MAIN_NAMES = [n.data for n in MAIN_NODES]


def label(node, level):
    return node.data if node.maxlevel == 1 else f"{node.data} L{level}"


# The ending: Cactus, Dinosaurs, Mazes (plus Water 1 and Fertilizer 1 which
# unlock Mazes) and finally the Leaderboard.
_ending_cache = {}

# Cheapest way to finish from main-upgrade levels `lv`.
# Returns (seconds, steps) where steps = [(label, cost, seconds), ...],
# or (None, None) if the Leaderboard cannot be reached from here.
def best_ending(lv):
    key = (lv["Drone Speed"], lv["Expand Farm Size"], lv["Trees"], lv["Pumpkins"])
    if key in _ending_cache:
        return _ending_cache[key]

    best = None
    if lv["Pumpkins"] >= 1 and lv["Expand Farm Size"] >= 3:   # dinosaurs need expand level 3
        for cactus in range(1, node_m.maxlevel + 1):          # final Cactus level
            for dino in range(1, node_p.maxlevel + 1):        # final Dinosaurs level
                for maze in range(1, node_l.maxlevel + 1):    # final Mazes level
                    result = _price_ending(lv, cactus, dino, maze)
                    if result is not None and (best is None or result[0] < best[0]):
                        best = result

    _ending_cache[key] = best
    return best

# Total time and step list for one choice of final levels.
def _price_ending(lv, cactus, dino, maze):
    final = dict(lv, Cactus=cactus, Dinosaurs=dino, Mazes=maze)
    rates = farm_rates(final)

    plan = [(node_m, level) for level in range(1, cactus + 1)]
    plan += [(node_g, 1), (node_i, 1)]
    plan += [(node_l, level) for level in range(1, maze + 1)]
    plan += [(node_p, level) for level in range(1, dino + 1)]
    plan += [(node_q, 1)]

    steps, total = [], 0.0
    for node, level in plan:
        cost = node.cost[level - 1]
        seconds = purchase_time(cost, rates)
        if seconds is None:
            return None
        steps.append((label(node, level), cost, seconds))
        total = round(total + seconds, 4)
    return total, steps


# explore() is a depth-first recursion.  At every point it
#   (a) tries to finish with the ending from here, and
#   (b) for each main upgrade that can be bought next, buys it and recurses.

def find_fastest_path(time_limit=TIME_LIMIT):
    best_total = None
    best_steps = None
    explored = 0
    path = []
    timed_out = False
    deadline = time.monotonic() + time_limit

    def explore(state, elapsed):
        nonlocal best_total, best_steps, explored, timed_out

        if timed_out:
            return
        if time.monotonic() >= deadline:
            timed_out = True
            return

        if best_total is not None and elapsed >= best_total:
            return
        explored += 1
        lv = dict(zip(MAIN_NAMES, state))

        result = best_ending(lv)
        if result is not None:
            ending_seconds, ending_steps = result
            total = round(elapsed + ending_seconds, 4)
            if best_total is None or total < best_total:
                best_total = total
                best_steps = list(path) + ending_steps

        rates = farm_rates(lv)
        for i, node in enumerate(MAIN_NODES):
            if timed_out:
                break                                 # stop trying siblings
            level = state[i]
            if level >= node.maxlevel:
                continue
            if lv.get(PARENT[node.data], 1) < 1:
                continue
            seconds = purchase_time(node.cost[level], rates)
            if seconds is None:
                continue

            path.append((label(node, level + 1), node.cost[level], seconds))
            explore(state[:i] + (level + 1,) + state[i + 1:],
                    round(elapsed + seconds, 4))
            path.pop()

    start = tuple(n.level for n in MAIN_NODES)
    try:
        explore(start, 0.0)
    except KeyboardInterrupt:                         # Ctrl+C also keeps the best so far
        timed_out = True
    return best_total, best_steps, explored, timed_out


# print the fastest path
def print_result(seconds):
    h, rest = divmod(int(seconds), 3600)
    m, s = divmod(rest, 60)
    return f"{h}h {m:02d}m {s:02d}s"


def cost_text(cost):
    return ", ".join(f"{amount:,} {res.replace('_', ' ')}" for res, amount in cost.items())


def main():
    print("Running, please wait...")

    total, steps, explored, timed_out = find_fastest_path()
    if total is None or steps is None:
        if timed_out:
            print("Stopped before any complete path to the Leaderboard was found.")
        else:
            print("No path to the Leaderboard was found.")
        return

    if timed_out:
        print("\n*** STOPPED EARLY: this is the best path found so far, "
              "not guaranteed to be the fastest. ***\n")

    print(f"FASTEST PATH: {len(steps)} purchases, {total:,.4f} seconds ({print_result(total)})")
    print(f"{'#':>3}  {'purchase':<22}{'cost':<40}{'farm seconds':>16}{'elapsed seconds':>18}")
    print("-" * 101)
    clock = 0.0
    for n, (name, cost, seconds) in enumerate(steps, 1):
        clock = round(clock + seconds, 4)
        print(f"{n:>3}  {name:<22}{cost_text(cost):<40}{seconds:>16,.4f}{clock:>18,.4f}")
    print(f"\npurchase sequences explored: {explored:,}")


if __name__ == "__main__":
    main()

# T, Please!