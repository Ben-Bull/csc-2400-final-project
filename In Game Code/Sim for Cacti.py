#Main sim stuff
filename = "FR_Cactus_Farming"
sim_items = {
	#Items.Hay: 1000,
	#Items.Wood: 1000,
	#Items.Carrot: 1000
}
sim_globals = {"amount" : 1000}
times = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
seed = 0
speedup = 256


clear()
print("Cactus Farming Sim")
for s in range(6): #Speed 1 - 5
	quick_print()
	quick_print("Speed: ", s)
	quick_print("Expand 0-9: ")
	quick_print("Amount farmed: ") 
	for e in range(10): #Expand 0 - 9
		sim_unlocks = {Unlocks.Expand: e, Unlocks.Speed: s, Unlocks.Plant: 1, Unlocks.Carrots: 1, Unlocks.Trees: 1, Unlocks.Pumpkins: 1, Unlocks.Cactus: 1} #Incriments unlocks
		time = simulate(filename, sim_unlocks, sim_items, sim_globals, seed, speedup)
		times[e] = time #stores time to output whole column at once
	quick_print()
	quick_print("times: ")
	for i in range(10):
		quick_print(times[i])