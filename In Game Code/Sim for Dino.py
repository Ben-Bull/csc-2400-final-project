#Main sim stuff
filename = "FR_Dino_Farming"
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
print("Bone Farming Sim")
for s in range(6): #Speed 1 - 5
	quick_print()
	quick_print("Speed: ", s)
	quick_print("Expand 0-9: ") 
	quick_print("Amount farmed: ")
	for e in range(7): #Expand 3 - 9, skips expand 0, 1, 2 because dinosaur doesnt work on a 1x1 or 1x3 or 3x3
		sim_unlocks = {Unlocks.Expand: e+3, Unlocks.Speed: s, Unlocks.Plant: 1, Unlocks.Carrots: 1, Unlocks.Trees: 1, Unlocks.Pumpkins: 1, Unlocks.Cactus: 1, Unlocks.Dinosaurs : 1} #Increments unlocks
		time = simulate(filename, sim_unlocks, sim_items, sim_globals, seed, speedup)
		times[e] = time #stores time to output whole column at once
	quick_print()
	quick_print("times: ")
	for i in range(7):
		quick_print(times[i])