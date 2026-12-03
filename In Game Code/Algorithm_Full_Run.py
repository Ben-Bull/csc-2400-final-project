import FR_Functions

#Paste steps here:
steps = [
Unlocks.Speed,
Unlocks.Expand,
Unlocks.Plant, 
Unlocks.Expand,
Unlocks.Speed,
Unlocks.Carrots,
Unlocks.Trees,
Unlocks.Expand,
Unlocks.Carrots,
Unlocks.Speed,
Unlocks.Fertilizer,
Unlocks.Fertilizer,
Unlocks.Grass,
Unlocks.Grass,
Unlocks.Trees,
Unlocks.Expand,
Unlocks.Grass,
Unlocks.Trees,
Unlocks.Carrots,
Unlocks.Speed,
Unlocks.Grass,
Unlocks.Trees,
Unlocks.Carrots,
Unlocks.Speed,
Unlocks.Grass,
Unlocks.Trees,
Unlocks.Carrots,
Unlocks.Carrots,
Unlocks.Pumpkins,
Unlocks.Pumpkins,
Unlocks.Pumpkins,
Unlocks.Pumpkins,
Unlocks.Pumpkins,
Unlocks.Expand,
Unlocks.Pumpkins,
Unlocks.Cactus,
Unlocks.Cactus,
Unlocks.Expand,
Unlocks.Expand,
Unlocks.Cactus,
Unlocks.Dinosaurs,
Unlocks.Dinosaurs,
Unlocks.Dinosaurs,
Unlocks.Dinosaurs,
Unlocks.Mazes,
Unlocks.Mazes,
Unlocks.Mazes,
Unlocks.Mazes,
Unlocks.Leaderboard
]

#Full run
for i in steps:
	quick_print()
	quick_print("Upgrade: ", i)
	cost = get_cost(i)
	
	
		
	#Farming the necessary resources
	
	if(Items.Bone in cost): #Checks if Bone is needed
		quick_print("Farming ", cost[Items.Bone], " Bone")
		FR_Functions.Bone_Farming(cost[Items.Bone]) #Farms the needed Bone
	
	if(Items.Weird_Substance in cost): #Checks if Weird Substance is needed
		quick_print("Farming ", cost[Items.Weird_Substance], " Weird Substance")
		FR_Functions.Substance_Farming(cost[Items.Weird_Substance]) #Farms the needed Weird Substance
		
	if(Items.Gold in cost): #Checks if Gold is needed
		quick_print("Farming ", cost[Items.Gold], " Gold")
		FR_Functions.Gold_farming(cost[Items.Gold]) #Farms the needed Gold
	
	if(Items.Cactus in cost): #Checks if Cactus is needed
		quick_print("Farming ", cost[Items.Cactus], " Cactus")
		FR_Functions.Cactus_Farming(cost[Items.Cactus]) #Farms the needed Cactus
	
	if(Items.Pumpkin in cost): #Checks if Pumpkin is needed
		quick_print("Farming ", cost[Items.Pumpkin], " Pumpkin")
		FR_Functions.Pumpkin_Farming(cost[Items.Pumpkin]) #Farms the needed Pumpkin
		
	if(Items.Carrot in cost): #Checks if Carrot is needed
		quick_print("Farming ", cost[Items.Carrot], "Carrot")
		FR_Functions.Carrot_Farming(cost[Items.Carrot]) #Farms the needed Carrot
	
	if(Items.Wood in cost): #Checks if Wood is needed
		quick_print("Farming ", cost[Items.Wood], " Wood")
		if(num_unlocked(Unlocks.Trees) > 0):
			FR_Functions.Tree_Farming(cost[Items.Wood]) #Farms Trees if possible
		else:
			FR_Functions.Bush_Farming(cost[Items.Wood]) #Farms Bushes if no Trees
	
	if(Items.Hay in cost): #Checks if Hay is needed
		quick_print("Farming ", cost[Items.Hay], " Hay")
		FR_Functions.Hay_Farming(cost[Items.Hay]) #Farms the needed Hay
		
	#Unlocking
	unlock(i)