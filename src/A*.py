import ast
import heapq
import itertools
import os

import tables         # farm-rate tables (crops/sec)

OUTPUT_FILE = "results.txt"
GOAL = "Leaderboard"

MAX_EXPANSIONS = 150000     # cap on the A* search before polishing the route


ITEM_SOURCES = {
    "Hay":             ("Grass",     1),   # Grass starts owned at level 1
    "Wood":            ("Trees",     0),   # bush wood is available with no unlock
    "Carrot":          ("Carrots",   0),
    "Pumpkin":         ("Pumpkins",  0),
    "Cactus":          ("Cactus",    0),
    "Bone":            ("Dinosaurs", 0),
    "Gold":            ("Mazes",     0),
    "Weird_Substance": ("Trees",     0),   # needs Trees: table is half the tree-wood rate
}
ALWAYS_AVAILABLE = {"Hay", "Wood"}

# Only unlocks that change production rates are worth searching.
SEARCH_UNLOCKS = ["Speed", "Expand", "Grass", "Carrots", "Trees", "Pumpkins",
                  "Cactus", "Dinosaurs", "Mazes", GOAL]


# ---------------------------------------------------------------------------
# Building blocks (yours)
# ---------------------------------------------------------------------------

def can_afford(inventory, cost):
    for item, needed in cost.items():
        have = inventory.get(item, 0)
        if have < needed:
            return False
    return True


def buy(inventory, cost):
    new_inventory = inventory.copy()
    for item, needed in cost.items():
        new_inventory[item] = new_inventory.get(item, 0) - needed
    return new_inventory


def next_cost(unlocks, levels, name):
    owned = levels.get(name, 0)
    total = len(unlocks[name])
    if owned >= total:
        return None
    return unlocks[name][owned]


def get_moves(unlocks, levels, inventory):
    """Purchases affordable RIGHT NOW (no waiting). Returns [(name, cost)]."""
    moves = []
    for name in unlocks:
        cost = next_cost(unlocks, levels, name)
        if cost is None:
            continue
        if can_afford(inventory, cost):
            moves.append((name, cost))
    return moves


# ---------------------------------------------------------------------------
# Reading unlocks_data.py
# ---------------------------------------------------------------------------

# Which item each "producer" unlock supplies in unlocks_data.py (Plant list = Wood, etc.)
ATTR_ITEM = {"Plant": "Wood", "Carrots": "Carrot", "Pumpkins": "Pumpkin",
             "Cactus": "Cactus", "Dinosaurs": "Bone", "Mazes": "Gold",
             "Fertilizer": "Weird_Substance"}


def load_unlocks():
    """{unlock name: [ {item name: amount, ...}, ... ]} from unlocks_data.py.

    The file is read as SOURCE TEXT, not imported. A cost like
        {"item": wood, "cost": 500, "item": carrot, "cost": 200}
    repeats the keys "item" and "cost"; a normal import keeps only the last pair
    (Python dicts can't hold duplicate keys), which silently drops the Wood.
    Parsing the source keeps every pair, so that level costs 500 Wood AND 200 Carrot.
    """
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "unlocks_data.py")
    with open(path) as f:
        tree = ast.parse(f.read())

    # attribute name <- constructor parameter (class Unlocks.__init__)
    cls = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == "Unlocks")
    init = next(n for n in cls.body if isinstance(n, ast.FunctionDef) and n.name == "__init__")
    params = [a.arg for a in init.args.args[1:]]
    attr_of_param = {st.value.id: st.targets[0].attr for st in init.body
                     if isinstance(st, ast.Assign) and isinstance(st.value, ast.Name)}

    # the cost lists inside GetUnlocksData, and which variable fills which attribute
    func = next(n for n in tree.body
                if isinstance(n, ast.FunctionDef) and n.name == "GetUnlocksData")
    lists, ctor = {}, None
    for st in func.body:
        if isinstance(st, ast.Assign) and isinstance(st.targets[0], ast.Name):
            if isinstance(st.value, ast.List):
                lists[st.targets[0].id] = st.value
            elif isinstance(st.value, ast.Call):
                ctor = st.value
    var_of_attr = {attr_of_param[p]: arg.id for p, arg in zip(params, ctor.args)}
    attr_of_var = {v: a for a, v in var_of_attr.items()}

    def is_hay(var):
        first = lists[var].elts[0]
        return any(isinstance(k, ast.Constant) and k.value == "item"
                   and isinstance(v, ast.Constant) and v.value is None
                   for k, v in zip(first.keys, first.values))

    def item_name(node):
        var = node.id
        if attr_of_var.get(var) in ATTR_ITEM:
            return ATTR_ITEM[attr_of_var[var]]
        if var in lists and is_hay(var):
            return "Hay"
        raise ValueError(f"unlocks_data.py: unrecognised cost item '{var}'")

    def level_cost(d):
        cost, pending = {}, None
        for k, v in zip(d.keys, d.values):
            if k.value == "item":
                pending = item_name(v)
            elif k.value == "cost":
                cost[pending] = ast.literal_eval(v)
        return cost

    unlocks = {name: [level_cost(d) for d in lists[var_of_attr[name]].elts]
               for name in SEARCH_UNLOCKS}

    # The file lists Leaderboard as one entry per item (2M Bone, then 1M Gold), but it
    # is ONE purchase that needs both, so merge those entries into a single level.
    merged = {}
    for lvl in unlocks[GOAL]:
        for item, amt in lvl.items():
            merged[item] = merged.get(item, 0) + amt
    unlocks[GOAL] = [merged]
    return unlocks



def table_rate(table, expand, speed):
    """Best crops/sec using any farm size you have unlocked (smaller farms allowed,
    which also smooths out noise in the measured data)."""
    expand = min(expand, len(table) - 1)
    speed = min(speed, 5)
    return max(table[e][speed] for e in range(expand + 1))


class Model:
    def __init__(self, unlocks):
        self.unlocks = unlocks
        self.cache = {}
        self.goal_levels = len(unlocks[GOAL])      # own every Leaderboard level
        self.required = self._required_purchases()
        self.max_rates = self._max_rates()

    def rate(self, item, levels):
        """Items per second at the current upgrades (0 if the crop is locked)."""
        crop, base = ITEM_SOURCES[item]
        crop_lvl = base + levels.get(crop, 0)
        speed = levels.get("Speed", 0)
        expand = levels.get("Expand", 0)
        trees = levels.get("Trees", 0) >= 1
        key = (item, speed, expand, trees, crop_lvl)
        if key in self.cache:
            return self.cache[key]

        if item == "Wood":
            table = tables.WOOD_TREES if trees else tables.WOOD_BUSHES
            mult = 2 ** (crop_lvl - 1) if trees else 1
        else:
            if crop_lvl < 1:
                self.cache[key] = 0.0
                return 0.0
            table = {
                "Hay": tables.HAY,
                "Carrot": tables.CARROTS_TREES if trees else tables.CARROTS_NO_TREES,
                "Pumpkin": tables.PUMPKINS,
                "Cactus": tables.CACTUS,
                "Bone": tables.BONES,
                "Gold": tables.GOLD,
                "Weird_Substance": tables.WEIRD_SUBSTANCE,
            }[item]
            mult = 2 ** (crop_lvl - 1)
        r = table_rate(table, expand, speed) * mult
        self.cache[key] = r
        return r

    def time_to_afford(self, cost, levels):
        """Seconds of farming, one item type at a time: sum(items needed / rate)."""
        total = 0.0
        parts = {}
        for item, need in cost.items():
            r = self.rate(item, levels)
            if r <= 0:
                return None, None
            t = need / r
            parts[item] = t
            total += t
        return total, parts

    # -- required purchases and heuristics ---------------------------------

    def _required_purchases(self):
        """{unlock: levels every route must own}: all Leaderboard levels, plus level 1
        of each crop unlock needed (through cost items) to produce those items."""
        req = {GOAL: self.goal_levels}
        queue = [GOAL]
        while queue:
            name = queue.pop()
            for lvl in range(req[name]):
                for item in self.unlocks[name][lvl]:
                    if item in ITEM_SOURCES and item not in ALWAYS_AVAILABLE:
                        crop = ITEM_SOURCES[item][0]
                        if crop not in req:
                            req[crop] = 1
                            queue.append(crop)
        return req

    def _max_rates(self):
        levels = {"Speed": 5, "Expand": 9}
        for crop, _ in ITEM_SOURCES.values():
            levels[crop] = len(self.unlocks[crop])
        return {item: self.rate(item, levels) for item in ITEM_SOURCES}

    def h_admissible(self, levels):
        """Never overestimates: mandatory items at the best rates you could ever reach."""
        need = {}
        for name, count in self.required.items():
            for lvl in range(levels.get(name, 0), count):
                for item, amt in self.unlocks[name][lvl].items():
                    need[item] = need.get(item, 0) + amt
        return sum(amt / self.max_rates[item] for item, amt in need.items())

    def h_current(self, levels):
        """Search guide: mandatory purchases at the CURRENT rates (crops treated as
        unlocked). Not a strict lower bound, but it steers well."""
        hypo = dict(levels)
        for name in self.required:
            hypo[name] = max(hypo.get(name, 0), 1)
        total = 0.0
        for name, count in self.required.items():
            for lvl in range(levels.get(name, 0), count):
                t, _ = self.time_to_afford(self.unlocks[name][lvl], hypo)
                total += t if t is not None else 1e12
        return total



def simulate(model, order):
    """Total seconds for a purchase order, or None if it can't be done."""
    levels = {}
    total = 0.0
    for name in order:
        cost = next_cost(model.unlocks, levels, name)
        if cost is None:
            return None
        wait, _ = model.time_to_afford(cost, levels)
        if wait is None:
            return None
        total += wait
        levels[name] = levels.get(name, 0) + 1
    return total if levels.get(GOAL, 0) >= model.goal_levels else None


def level_key(levels):
    return tuple(sorted((k, v) for k, v in levels.items() if v))


def a_star(model, weight=1.0, use_current=True):
    """Search over levels owned. Farming exactly the shortfall leaves no leftover
    stock, so the levels alone identify a state."""
    unlocks = model.unlocks
    h = model.h_current if use_current else model.h_admissible
    counter = itertools.count()
    start = {}
    heap = [(weight * h(start), next(counter), 0.0, start)]
    best_g = {level_key(start): 0.0}
    parent = {}
    expansions = 0

    while heap and expansions < MAX_EXPANSIONS:
        f, _, g, levels = heapq.heappop(heap)
        key = level_key(levels)
        if g > best_g.get(key, float("inf")):
            continue
        if levels.get(GOAL, 0) >= model.goal_levels:
            order = []
            while key in parent:
                key, name = parent[key]
                order.append(name)
            order.reverse()
            return order, expansions
        expansions += 1
        for name in SEARCH_UNLOCKS:
            cost = next_cost(unlocks, levels, name)
            if cost is None:
                continue
            wait, _ = model.time_to_afford(cost, levels)
            if wait is None:
                continue
            new_levels = dict(levels)
            new_levels[name] = new_levels.get(name, 0) + 1
            nkey = level_key(new_levels)
            ng = g + wait
            if ng < best_g.get(nkey, float("inf")):
                best_g[nkey] = ng
                parent[nkey] = (key, name)
                heapq.heappush(heap, (ng + weight * h(new_levels),
                                      next(counter), ng, new_levels))
    return None, expansions


def polish(model, order):
    """Hill-climb: delete a purchase, move one, or insert one, keeping any change
    that lowers the total time. Repeats until nothing improves."""
    best = simulate(model, order)
    improved = True
    while improved:
        improved = False
        n = len(order)
        candidates = []
        for i in range(n):                                  # delete
            candidates.append(order[:i] + order[i + 1:])
        for i in range(n):                                  # move
            rest = order[:i] + order[i + 1:]
            for j in range(n):
                if j != i:
                    candidates.append(rest[:j] + [order[i]] + rest[j:])
        for name in SEARCH_UNLOCKS:                         # insert
            for j in range(n + 1):
                candidates.append(order[:j] + [name] + order[j:])
        for cand in candidates:
            t = simulate(model, cand)
            if t is not None and t < best - 1e-9:
                order, best, improved = cand, t, True
                break
    return order, best


def explain(model, order):
    levels = {}
    steps = []
    for name in order:
        cost = next_cost(model.unlocks, levels, name)
        wait, parts = model.time_to_afford(cost, levels)
        levels[name] = levels.get(name, 0) + 1
        steps.append((name, levels[name], cost, wait, parts))
    return steps


# ---------------------------------------------------------------------------
# Output
# ---------------------------------------------------------------------------

def fmt(seconds):
    s = int(round(seconds))
    d, s = divmod(s, 86400)
    h, s = divmod(s, 3600)
    m, s = divmod(s, 60)
    parts = []
    if d:
        parts.append(f"{d}d")
    if d or h:
        parts.append(f"{h}h")
    if d or h or m:
        parts.append(f"{m}m")
    parts.append(f"{s}s")
    return " ".join(parts)


def write_results(path, steps, total, expansions, lower_bound):
    L = []
    L.append("FASTEST ROUTE TO THE LEADERBOARD UNLOCK")
    L.append("=" * 64)
    if not steps:
        L.append("No route found.")
    else:
        L.append(f"Total time: {fmt(total)}  ({total:,.0f} seconds)")
        L.append(f"A* states expanded (may not be most optimal): {expansions:,}")
        L.append("")
        L.append("STEPS")
        L.append("-" * 64)
        clock = 0.0
        for i, (name, lvl, cost, wait, parts) in enumerate(steps, 1):
            clock += wait
            need = ", ".join(f"{amt:,} {item}" for item, amt in cost.items())
            how = ", ".join(f"{item} {fmt(t)}" for item, t in parts.items())
            L.append(f"{i:>2}. {name} level {lvl}   (costs {need})")
            L.append(f"      farm {fmt(wait)}: {how}")
            L.append(f"      clock: {fmt(clock)}")
        L.append("")
        L.append("TIME SPENT FARMING EACH ITEM")
        per = {}
        for _, _, _, _, parts in steps:
            for item, t in parts.items():
                per[item] = per.get(item, 0) + t
        for item, t in sorted(per.items(), key=lambda kv: -kv[1]):
            L.append(f"  {item:<16} {fmt(t):>14}   ({100 * t / total:4.1f}%)")
        L.append("")
        L.append("UNLOCK ORDER FOR GAME CODE:")
        for name, *_ in steps:
            L.append(f"Unlocks.{name},")
 
    text = "\n".join(L) + "\n"
    with open(path, "w") as f:
        f.write(text)
    return text


def main():
    model = Model(load_unlocks())

    # Several A* runs with different search "greediness", each polished; keep the best.
    best_order, best_total, expansions = None, None, 0
    for w in (0.5, 0.75, 1.0, 1.5, 2.0):
        order, exp = a_star(model, weight=w)
        expansions += exp
        if order is None:
            continue
        order, total = polish(model, order)
        print(f"seed weight {w}: {fmt(total)}")
        if best_total is None or total < best_total:
            best_order, best_total = order, total
    if best_order is None:
        print(write_results(OUTPUT_FILE, [], 0, expansions, 0))
        return
    order, total = best_order, best_total
    steps = explain(model, order)
    print(write_results(OUTPUT_FILE, steps, total, expansions,
                        model.h_admissible({})))


if __name__ == "__main__":
    main()