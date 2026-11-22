'''
    Author - Caelum Pitts
    Date - 11/20/26
    Purpose - Brute Force solving algorithm
'''
from tree import *
#from unlocks_data import GetUnlocksData

def bruteforce():
    #unlocks = GetUnlocksData()
    avail = root.children  # list of available nodes/upgrades
    items = Items()

    # DONE: look at the costs of all available nodes
    while items.Bone < 2000000 or items.Gold < 1000000:
        costs = []
        for node in avail:
            costs.append(node.cost[node.level])
    
        # DONE: farm until something is purchasable
        bought = False
        while bought == False:
            pass    # FIXME: implement actual farming

            i = 0   # to keep track of which upgrade is being bought
            for type, amount in costs:
                current = getattr(items, type)

                if current >= amount:
                    # DONE: buy it
                    new_current = current - amount
                    setattr(items, type, new_current)

                    buy = avail[i]
                    bought = True
                    break 

                i += 1

    # DONE: update list of available nodes/upgrades
    for child in buy.children:
        if not child in avail:
            avail.append(child)

    if buy.level < buy.maxlevel:
        buy.level += 1

# T, Please!