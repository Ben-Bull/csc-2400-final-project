'''
    Author - Ben Bull
    Date of Creation - Nov 26 2026
    Date of Last Update - Nov 27 2026
    Purpose - Runs a genetic algorithm on the rooted directed tree in tree.py
    AI Disclaimer - This was very heavily reliant on AI to create, I was not taught what a
                    rooted directed tree is and that's what this looks to be rather than the
                    weighted undirected tree I was promised. My blame wheel says I blame AP Gov so
'''

import random

from treegenetic import root
from tablesgenetic import RESOURCE_RATES, RESOURCE_RATES_WITH_TREES


# Starting inventory
STARTING_INVENTORY = {
    "Hay": 0,
    "Wood": 0,
    "Carrot": 0,
    "Pumpkin": 0,
    "Cactus": 0,
    "Bone": 0,
    "Gold": 0,
    "Weird Substance": 0,
}

# Growth-table settings
SPEED_INDEX = 0       # Table column: 0 through 5
MAX_TICKS = 100_000

# Genetic algorithm settings
POPULATION_SIZE = 100
GENERATIONS = 100
ELITE_COUNT = 10
MUTATION_RATE = 0.05
RANDOM_SEED = 42

# Growth-table settings
SPEED_INDEX = 0       # Table column: 0 through 5
MAX_TICKS = 100_000
SECONDS_PER_TICK = 60  # Set this to the game's real seconds per simulator tick

# These must match the node.data strings in tree.py.
FARM_SIZE_NODE = "Expand Farm Size"
TREES_NODE = "Trees"
FINAL_NODE = "Leaderboard"


def collect_nodes(tree_root):
    """Return all non-root upgrade nodes."""
    result = []

    def visit(parent):
        for child in parent.children:
            result.append(child)
            visit(child)

    visit(tree_root)
    return result


def build_parent_map(tree_root):
    """Map each upgrade node to its parent node."""
    parent_map = {}

    def visit(parent):
        for child in parent.children:
            parent_map[child] = parent
            visit(child)

    visit(tree_root)
    return parent_map


def max_level(node):
    return min(node.maxlevel, len(node.cost))


def farm_index_for_level(level):
    """
    Map Expand Farm Size's level to a growth-table row.
    Edit this if your game's level-to-farm-size mapping differs.
    """
    return min(max(level, 0), 9)


def estimate_game_time(ticks, seconds_per_tick):
    """Convert simulated ticks to estimated real-world game time."""
    total_seconds = ticks * seconds_per_tick

    days, remainder = divmod(int(total_seconds), 86_400)
    hours, remainder = divmod(remainder, 3_600)
    minutes, seconds = divmod(remainder, 60)

    parts = []
    if days:
        parts.append(f"{days} day{'s' if days != 1 else ''}")
    if hours:
        parts.append(f"{hours} hour{'s' if hours != 1 else ''}")
    if minutes:
        parts.append(f"{minutes} minute{'s' if minutes != 1 else ''}")
    if seconds or not parts:
        parts.append(f"{seconds} second{'s' if seconds != 1 else ''}")

    return ", ".join(parts)



def can_afford(inventory, cost):
    return all(
        inventory.get(resource, 0) >= amount
        for resource, amount in cost.items()
    )


def simulate(priority_order, nodes, parent_map):
    """
    Simulate one strategy.

    priority_order is a permutation of nodes. At each tick, the simulator
    generates resources, then buys the first affordable upgrade in that
    priority order whose parent is unlocked.
    """
    inventory = STARTING_INVENTORY.copy()
    levels = {node: 0 for node in nodes}
    levels[root] = root.level
    purchase_order = []

    for tick in range(1, MAX_TICKS + 1):
        farm_level = levels.get(
            next(
                (node for node in nodes if node.data == FARM_SIZE_NODE),
                None,
            ),
            0,
        )
        farm_index = farm_index_for_level(farm_level)

        trees_unlocked = any(
            node.data == TREES_NODE and levels[node] > 0
            for node in nodes
        )
        rate_tables = (
            RESOURCE_RATES_WITH_TREES
            if trees_unlocked
            else RESOURCE_RATES
        )

        # Generate one interval of resources.
        for resource, table in rate_tables.items():
            inventory[resource] = inventory.get(resource, 0) + table[
                farm_index
            ][SPEED_INDEX]

        # Buy at most one upgrade this tick, following this genome's order.
        for node in priority_order:
            parent = parent_map[node]

            if levels.get(parent, 0) <= 0:
                continue

            current_level = levels[node]
            if current_level >= max_level(node):
                continue

            # Cost at index current_level is the cost of the next level.
            cost = node.cost[current_level]

            if can_afford(inventory, cost):
                for resource, amount in cost.items():
                    inventory[resource] -= amount

                levels[node] += 1
                purchase_order.append(f"{node.data} (level {levels[node]})")
                break

        # Stop when the final upgrade has been purchased.
        if any(
            node.data == FINAL_NODE and levels[node] > 0
            for node in nodes
        ):
            return {
                "success": True,
                "ticks": tick,
                "levels": levels,
                "inventory": inventory,
                "purchase_order": purchase_order,
            }

    return {
        "success": False,
        "ticks": MAX_TICKS,
        "levels": levels,
        "inventory": inventory,
        "purchase_order": purchase_order,
    }


def fitness(result):
    """
    Higher is better:
    successful runs beat unsuccessful runs;
    among successful runs, fewer ticks is better;
    for unsuccessful runs, more purchased upgrade levels is better.
    """
    total_levels = sum(
        level
        for node, level in result["levels"].items()
        if node is not root
    )

    if result["success"]:
        return (1, -result["ticks"], total_levels)

    return (0, total_levels, -result["ticks"])


def order_crossover(first, second):
    """Order-preserving crossover for two node permutations."""
    size = len(first)

    if size < 2:
        return first[:]

    left, right = sorted(random.sample(range(size), 2))
    child = [None] * size
    child[left:right + 1] = first[left:right + 1]

    remaining = [
        node for node in second
        if node not in child
    ]

    remaining_index = 0
    for i in range(size):
        if child[i] is None:
            child[i] = remaining[remaining_index]
            remaining_index += 1

    return child


def mutate(order):
    """Swap two positions in the priority order."""
    result = order[:]

    if len(result) >= 2 and random.random() < MUTATION_RATE:
        i, j = random.sample(range(len(result)), 2)
        result[i], result[j] = result[j], result[i]

    return result


def genetic_search(tree_root):
    random.seed(RANDOM_SEED)

    nodes = collect_nodes(tree_root)
    parent_map = build_parent_map(tree_root)

    population = [
        random.sample(nodes, len(nodes))
        for _ in range(POPULATION_SIZE)
    ]

    best_order = None
    best_result = None

    for generation in range(GENERATIONS):
        evaluated = [
            (fitness(simulate(order, nodes, parent_map)), order)
            for order in population
        ]
        evaluated.sort(key=lambda item: item[0], reverse=True)

        generation_best_fitness, generation_best_order = evaluated[0]
        generation_best_result = simulate(
            generation_best_order,
            nodes,
            parent_map,
        )

        if (
            best_result is None
            or fitness(generation_best_result) > fitness(best_result)
        ):
            best_order = generation_best_order[:]
            best_result = generation_best_result

        print(
            f"Generation {generation + 1}/{GENERATIONS}: "
            f"success={generation_best_result['success']}, "
            f"ticks={generation_best_result['ticks']}"
        )

        elites = [
            order[:]
            for _, order in evaluated[:ELITE_COUNT]
        ]
        parents = [
            order
            for _, order in evaluated[:max(2, POPULATION_SIZE // 2)]
        ]

        new_population = elites[:]

        while len(new_population) < POPULATION_SIZE:
            first = random.choice(parents)
            second = random.choice(parents)
            child = order_crossover(first, second)
            child = mutate(child)
            new_population.append(child)

        population = new_population

    return best_order, best_result


if __name__ == "__main__":
    best_order, result = genetic_search(root)

    print("\nBest strategy:")
    for position, node in enumerate(best_order, start=1):
        print(f"  {position}. {node.data}")

    if result["success"]:
        print(f"\n{FINAL_NODE} unlocked after {result['ticks']} ticks.")
    else:
        print(f"\n{FINAL_NODE} was not unlocked within {MAX_TICKS} ticks.")

    print("\nUpgrade levels reached:")
    for node, level in result["levels"].items():
        if node is not root and level > 0:
            print(f"  {node.data}: level {level}")

    print("\nResources remaining:")
    for resource, amount in result["inventory"].items():
        print(f"  {resource}: {amount:.2f}")

    if result["success"]:
        print(f"\n{FINAL_NODE} unlocked after {result['ticks']} ticks.")
        print(
            "Estimated game time: "
            f"{estimate_game_time(result['ticks'], SECONDS_PER_TICK)}"
        )
    else:
        print(f"\n{FINAL_NODE} was not unlocked within {MAX_TICKS} ticks.")
        print(
            "Simulated up to: "
            f"{estimate_game_time(result['ticks'], SECONDS_PER_TICK)}"
    )
