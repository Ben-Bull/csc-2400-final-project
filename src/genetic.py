'''
    Author - Ben Bull
    Date of Creation - Nov 26 2026
    Date of Last Update - Nov 27 2026
    Purpose - Runs a genetic algorithm on the rooted directed tree in tree.py
    AI Disclaimer - This was very heavily reliant on AI to create, I was not taught what a
                    rooted directed tree is and that's what this looks to be rather than the
                    weighted undirected tree I was promised. My blame wheel says I blame AP Gov so
'''

from treegenetic import *
import random

def collect_upgrade_nodes(root):
    # Return all upgrade nodes in tree order, excluding the root.
    nodes = []

    def visit(parent):
        for child in parent.children:
            nodes.append(child)
            visit(child)

    visit(root)
    return nodes


def make_parent_indexes(root, nodes):
    # Map each upgrade node to its parent's index; root's children map to None.
    indexes = {node.data: i for i, node in enumerate(nodes)}
    parent_indexes = []

    def visit(parent):
        for child in parent.children:
            parent_indexes.append(None if parent is root else indexes[parent.data])
            visit(child)

    visit(root)
    return parent_indexes


def normalize_genome(genome, nodes, parent_indexes):
    # Clamp levels and enforce that a purchased child requires its parent.
    result = []

    for i, node in enumerate(nodes):
        max_allowed = min(node.maxlevel, len(node.cost))
        level = max(0, min(int(genome[i]), max_allowed))

        parent_index = parent_indexes[i]
        if parent_index is not None and result[parent_index] == 0:
            level = 0

        result.append(level)

    return result


def resource_totals(genome, nodes):
    # Sum the costs of all chosen upgrade levels.
    totals = {}

    for level, node in zip(genome, nodes):
        for cost in node.cost[:level]:
            for item, amount in cost.items():
                totals[item] = totals.get(item, 0) + amount

    return totals


def genetic_upgrade_search(root, budgets, population_size=150, generations=500, mutation_rate=0.15, seed=None,):
    """
    Find a feasible upgrade plan maximizing the number of upgrade levels.

    budgets: dict such as {"Hay": 500, "Wood": 2000, "Carrot": 1000}
    """
    if seed is not None:
        random.seed(seed)

    nodes = collect_upgrade_nodes(root)
    parent_indexes = make_parent_indexes(root, nodes)

    if not nodes:
        return [], {}

    def random_genome():
        genome = [
            random.randint(0, min(node.maxlevel, len(node.cost)))
            for node in nodes
        ]
        return normalize_genome(genome, nodes, parent_indexes)

    def evaluate(genome):
        totals = resource_totals(genome, nodes)

        # Reject plans that exceed any supplied resource budget.
        if any(totals.get(item, 0) > limit for item, limit in budgets.items()):
            return None

        # Fitness: maximize the number of purchased levels.
        return sum(genome)

    population = [random_genome() for _ in range(population_size)]

    # Include the no-upgrades plan, which is always budget-feasible.
    population[0] = [0] * len(nodes)

    best = population[0]
    best_score = 0

    for _ in range(generations):
        scored = [(evaluate(g), g) for g in population]
        feasible = [(score, g) for score, g in scored if score is not None]

        if feasible:
            generation_best_score, generation_best = max(
                feasible, key=lambda pair: pair[0]
            )
            if generation_best_score > best_score:
                best_score = generation_best_score
                best = generation_best[:]

        # Keep the best feasible plans as parents.
        feasible.sort(key=lambda pair: pair[0], reverse=True)
        parents = [g for _, g in feasible[:max(2, population_size // 5)]]

        if not parents:
            parents = [[0] * len(nodes)]

        new_population = [best[:]]

        while len(new_population) < population_size:
            first = random.choice(parents)
            second = random.choice(parents)

            # Crossover: combine parts of two candidate upgrade plans.
            child = [
                random.choice((a, b))
                for a, b in zip(first, second)
            ]

            # Mutation: change one node's chosen level.
            if random.random() < mutation_rate:
                i = random.randrange(len(nodes))
                child[i] = random.randint(
                    0, min(nodes[i].maxlevel, len(nodes[i].cost))
                )

            child = normalize_genome(child, nodes, parent_indexes)
            new_population.append(child)

        population = new_population

    totals = resource_totals(best, nodes)
    plan = {
        node.data: level
        for node, level in zip(nodes, best)
        if level > 0
    }

    return plan, totals


# Example budgets — replace these with your available amounts.
budgets = {
    "Hay": 10000,
    "Wood": 20000,
    "Carrot": 10000,
    "Pumpkin": 5000,
    "Cactus": 0,
    "Bone": 0,
    "Gold": 0,
    "Weird Substance": 0,
}

plan, spent = genetic_upgrade_search(root, budgets, seed = random.seed())

print("Chosen upgrade levels:")
for data, level in plan.items():
    print(f"  {data}: level {level}")

print("\nResources spent:")
for item, amount in spent.items():
    print(f"  {item}: {amount}")
