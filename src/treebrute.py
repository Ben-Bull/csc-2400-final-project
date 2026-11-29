'''
    Author - Ben Bull
    Date of Creation - Nov 20 2026
    Purpose - Serve as tree for the algorithms
'''

#node for tree, with each node having an initial level of 0 and costing an item to upgrade
class Node:
    def __init__(self, data, level, maxlevel, cost = None):
        self.data = data
        self.children = []
        self.level = level
        self.maxlevel = maxlevel
        if not cost is None:
            self.cost = cost
        else:
            self.cost = []

#list of items used as currency
class Items:
    def __init__(self):
        self.Hay = "Hay"
        self.Wood = "Wood"
        self.Carrot = "Carrot"
        self.Pumpkin = "Pumpkin"
        self.Cactus = "Cactus"
        self.Gold = "Gold"
        self.Bone = "Bone"
        self.Weird_Substance = "Weird_Substance"

items = Items()

#creating all nodes
root = Node("Start", 1, 1)
node_b = Node("Drone Speed", 0, 5, [
		{items.Hay: 20},
		{items.Wood: 20},
		{items.Wood: 50, items.Carrot: 50},
		{items.Carrot: 500},
		{items.Carrot: 1000}
	])
node_c = Node("Grass Yield", 0, 10, [
		{items.Hay: 100},
		{items.Hay: 300},
		{items.Wood: 500},
		{items.Wood: 2500},
		{items.Wood: 12500},
		{items.Wood: 62500},
		{items.Wood: 312000},
		{items.Wood: 1560000},
		{items.Wood: 7810000},
		{items.Wood: 39100000}
	])
node_d = Node("Expand Farm Size", 0, 9, [
		{items.Hay: 30},
		{items.Wood: 20},
		{items.Wood: 30, items.Carrot: 20},
		{items.Wood: 100, items.Carrot: 50},
		{items.Pumpkin: 1000},
		{items.Pumpkin: 8000},
		{items.Pumpkin: 64000},
		{items.Pumpkin: 512000},
		{items.Pumpkin: 4100000}
	])
node_e = Node("Plant", 0, 1, [{items.Hay: 50}])
node_f = Node("Carrots", 0, 10, [
		{items.Wood: 50},
		{items.Wood: 250},
		{items.Wood: 1250},
		{items.Wood: 6250},
		{items.Wood: 31200},
		{items.Wood: 156000},
		{items.Wood: 781000},
		{items.Wood: 3910000},
		{items.Wood: 19500000},
		{items.Wood: 97700000}
	])
node_g = Node("Water", 0, 9, [
		{items.Wood: 50},
		{items.Wood: 200},
		{items.Wood: 800},
		{items.Wood: 3200},
		{items.Wood: 12800},
		{items.Wood: 51200},
		{items.Wood: 205000},
		{items.Wood: 819000},
		{items.Wood: 3280000}
	])
node_h = Node("Trees", 0, 10, [
		{items.Wood: 50, items.Carrot: 70},
		{items.Hay: 300},
		{items.Hay: 1200},
		{items.Hay: 4800},
		{items.Hay: 19200},
		{items.Hay: 76800},
		{items.Hay: 307000},
		{items.Hay: 1230000},
		{items.Hay: 4920000},
		{items.Hay: 19700000}
	])
node_i = Node("Fertilizer", 0, 4, [
		{items.Wood: 500},
		{items.Wood: 1500},
		{items.Wood: 9000},
		{items.Wood: 54000}
	])
node_j = Node("Sunflowers", 0, 1, [{items.Carrot: 500}])
node_k = Node("Pumpkins", 0, 10, [
		{items.Wood: 500, items.Carrot: 200},
		{items.Carrot: 1000},
		{items.Carrot: 4000},
		{items.Carrot: 16000},
		{items.Carrot: 64000},
		{items.Carrot: 256000},
		{items.Carrot: 1020000},
		{items.Carrot: 4100000},
		{items.Carrot: 16400000},
		{items.Carrot: 65500000}
	])
node_l = Node("Mazes", 0, 6, [
		{items.Weird_Substance: 1000},
		{items.Cactus: 12000},
		{items.Cactus: 72000},
		{items.Cactus: 432000},
		{items.Cactus: 2590000},
		{items.Cactus: 15600000}
	])
node_m = Node("Cactus", 0, 6, [
		{items.Pumpkin: 5000},
		{items.Pumpkin: 20000},
		{items.Pumpkin: 120000},
		{items.Pumpkin: 720000},
		{items.Pumpkin: 4320000},
		{items.Pumpkin: 25900000}
	])
node_n = Node("PolyCulture", 0, 5, [
		{items.Pumpkin: 3000},
		{items.Bone: 10000},
		{items.Bone: 50000},
		{items.Bone: 250000},
		{items.Bone: 1250000}
	])
node_o = Node("Megafarm", 0, 5, [
		{items.Gold: 2000},
		{items.Gold: 8000},
		{items.Gold: 32000},
		{items.Gold: 128000},
		{items.Gold: 512000}
	])
node_p = Node("Dinosaurs", 0, 6, [
		{items.Cactus: 2000},
		{items.Cactus: 12000},
		{items.Cactus: 72000},
		{items.Cactus: 432000},
		{items.Cactus: 2590000},
		{items.Cactus: 15600000}
	])
# THIS IS THE WINNING NODE; IT IS INDEPENDENT OF THE TREE
node_q = Node("Leaderboard", 0, 1, [{
		items.Bone: 2000000,
		items.Gold: 1000000
	}])

#forming the tree
root.children.append(node_b)
root.children.append(node_c)
node_b.children.append(node_d)
node_b.children.append(node_e)
node_e.children.append(node_f)
node_f.children.append(node_g)
node_f.children.append(node_h)
node_g.children.append(node_i)
node_g.children.append(node_j)
node_h.children.append(node_k)
node_i.children.append(node_l)
node_k.children.append(node_m)
node_k.children.append(node_n)
node_l.children.append(node_o)
node_m.children.append(node_p)

#THIS IS TO TEST THAT THE TREE PRINTED CORRECTLY

# print("Tree Data: ")

# print("\nLayer 1: ")
# print(root.data)

# print("\nLayer 2: ")
# for i in root.children:
#     print(i.data)

# print("\nLayer 3: ")
# for i in node_b.children:
#     print(i.data)

# print("\nLayer 4: ")
# for i in node_e.children:
#     print(i.data)

# print("\nLayer 5: ")
# for i in node_f.children:
#     print(i.data)

# print("\nLayer 6: ")
# print("\nChildren of Water: ")
# for i in node_g.children:
#     print(i.data)

# print("\nChildren of Trees: ")
# for i in node_h.children:
#     print(i.data)

# print("\nLayer 7: ")
# print("\nChildren of Fertilizer: ")
# for i in node_i.children:
#     print(i.data)

# print("\nChildren of Pumpkins: ")
# for i in node_k.children:
#     print(i.data)

# print("\nLayer 8: ")
# print("\nChildren of Mazes: ")
# for i in node_l.children:
#     print(i.data)

# print("\nChildren of Cactus: ")
# for i in node_m.children:
#     print(i.data)