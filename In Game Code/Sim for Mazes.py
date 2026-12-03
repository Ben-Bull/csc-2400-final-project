#Main sim stuff
filename = "FR_Maze_Farming"
sim_items = {
	Items.Fertilizer : 10000
}
sim_globals = {"amount" : 1000}
times = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
seed = 0
speedup = 256


clear()
print("Maze Farming Sim")
for s in range(6): #Speed 1 - 5
	quick_print()
	quick_print("Speed: ", s)
	quick_print("Expand 2-9: ") 
	quick_print("Amount farmed: ")
	for e in range(8): #Expand 0 - 9
		sim_unlocks = {
		Unlocks.Expand: e+2,
		Unlocks.Speed: s,
		Unlocks.Plant: 1,
		Unlocks.Trees: 1,
		Unlocks.Fertilizer: 1,
		Unlocks.Mazes: 1
		} #Incriments unlocks
		time = simulate(filename, sim_unlocks, sim_items, sim_globals, seed, speedup)
		times[e] = time #stores time to output whole column at once
	quick_print()
	quick_print("times: ")
	for i in range(8):
		quick_print(times[i])