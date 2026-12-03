#Farms Items.Hay
def Hay_Farming(amount):

	if(num_items(Items.Hay) > amount):
		return
		
	clear()

	num = amount
	
	while(num_items(Items.Hay) < num):
		for i in range(get_world_size()):
			for j in range(get_world_size()):
				if(num_items(Items.Hay) >= num):
					return
				if(can_harvest()):
					harvest()
					move(North)
			if(can_harvest()):
				harvest()
			move(East)
		
			
#Farms Items.Wood using Entities.Bush
def Bush_Farming(amount):

	if(num_items(Items.Wood) > amount):
		return
	clear()
	
	num = amount
	
	#Planting bushes
	for i in range(get_world_size()):
		for j in range(get_world_size()):
			plant(Entities.Bush)
			move(North)
		move(East)
	
	#Harvesting bushes
	while(num_items(Items.Wood) < num):
		for i in range(get_world_size()): #Moves East for world size
			for j in range(get_world_size()): #Moves North for world size
				if(num_items(Items.Wood) >= num): #Checks if it has hit the limit
					return 
				if(can_harvest()):
					harvest()
					plant(Entities.Bush)
				move(North)
			if(can_harvest()):
				harvest()
				plant(Entities.Bush)
			move(East)
		
				
#Farms Items.Carrot
def Carrot_Farming(amount):
	
	
	num = amount
	
	clear()
	
	#Calculating the wood and hay needed

	needed = num
	
	#Farming hay and wood for planting
	if(num_unlocked(Unlocks.Trees)	> 0):
		Tree_Farming(needed + 2**(num_unlocked(Unlocks.Carrots)-1))
	else:
		Bush_Farming(needed)
	Hay_Farming(needed)
	
	harvest()
	clear()
	
	#Planting carrots
	if(num_unlocked(Unlocks.Expand) != 1):
		for i in range(get_world_size()):
			for j in range(get_world_size()):
				till()
				plant(Entities.Carrot)
				move(North)
			move(East)
	else:
		for i in range(get_world_size()):
			till()
			plant(Entities.Carrot)
			move(North)

	#Harvesting carrots while replanting
	while(num_items(Items.Carrot) < num):
		for i in range(get_world_size()): #Moves East for world size
			for j in range(get_world_size()): #Moves North for world size
				if(num_items(Items.Carrot) >= num): #Checks if it has hit the limit
					return 
				if(can_harvest()):
					harvest()
					plant(Entities.Carrot)
				move(North)
			if(can_harvest()):
				harvest()
				plant(Entities.Carrot)
			if(get_entity_type() != Entities.Carrot):
				plant(Entities.Carrot)
			move(East)
	
	#Harvesting carrots without replanting
	for i in range(get_world_size()): #Moves East for world size
		for j in range(get_world_size()): #Moves North for world size
			if(can_harvest()):
				harvest()
			move(North)
		if(can_harvest()):
			harvest()
		move(East)
				
		
#Farms Items.Wood using Entities.Tree and Entities.Bush
def Tree_Farming(amount):

	clear()
	if(num_items(Items.Wood) > amount):
		return
	
	num = amount

	
	#Planting trees
	for i in range(get_world_size()):
		if(get_pos_x() % 2 == 0): #Plants trees first
			for j in range(get_world_size()):
				if(get_pos_y() % 2 == 0):
					plant(Entities.Tree)
				else:
					plant(Entities.Bush)
				move(North)
		else: #Plants bushes first
			for j in range(get_world_size()):
				if(get_pos_y() % 2 == 0):
					plant(Entities.Bush)
				else:
					plant(Entities.Tree)
				move(North)
		move(East)	

	
	#Harvesting trees
	while(num_items(Items.Wood) < num):
		for i in range(get_world_size()): #Moves East for world size
			for j in range(get_world_size()): #Moves North for world size
				if(num_items(Items.Wood) >= num): #Checks if it has hit the limit
					return 
				if(can_harvest()): #Harvesting
					if(get_entity_type() == Entities.Tree):
						harvest()
						plant(Entities.Tree)
					else:
						harvest()
						plant(Entities.Bush)
				move(North)
			if(can_harvest()): #Harvesting
				if(get_entity_type() == Entities.Tree):
						harvest()
						plant(Entities.Tree)
				else:
					harvest()
					plant(Entities.Bush)
			move(East)
	
	# harvests without replanting
	for i in range(get_world_size()): #Moves East for world size
		for j in range(get_world_size()): #Moves North for world size
			if(can_harvest()):
				harvest()
			move(North)
		if(can_harvest()):
			harvest()
		move(East)
				
	
	
#Farms Items.Pumpkin
def Pumpkin_Farming(amount):
	
	if(num_items(Items.Pumpkin) > amount):
		return
	
	harvest()
	clear()

	num = num_items(Items.Pumpkin) + amount #script needs to farm up to this many Pumpkins
	
	#Loops until pumpkin needs are met
	while(num_items(Items.Pumpkin) < num):
		
		#Farming carrots for planting pumpkins
		carrot = num_items(Items.Carrot)
		needed = num - num_items(Items.Pumpkin)
		Carrot_Farming(needed)
		clear()
		
		#Uses the new carrots
		while(num_items(Items.Carrot) > carrot):
				
			#Planting and harvesting pumpkins
			for i in range(get_world_size()):
				for j in range(get_world_size()):
					if(num_items(Items.Pumpkin) >= num): #Checks if it has hit the limit
						return
					if(get_ground_type() != Grounds.Soil):
						till()
					plant(Entities.Pumpkin)
					if(get_entity_type() == Entities.Dead_Pumpkin): #Removes dead pumpkins
						harvest()
						if(num_items(Items.Carrot) > num_items(Items.Carrot)**(num_unlocked(Unlocks.Pumpkins)-1)):
							plant(Entities.Pumpkin)
					if(can_harvest()):
						harvest()
						if(num_items(Items.Carrot) > num_items(Items.Carrot)**(num_unlocked(Unlocks.Pumpkins)-1)):
							plant(Entities.Pumpkin)
					move(North)
				move(East)
			for i in range(get_world_size()):
				for j in range(get_world_size()):
					if(can_harvest()):
						harvest()
					move(North)
				move(East)
				if(can_harvest()):
					harvest()

#Farms Items.Cactus
def Cactus_Farming(amount):
	
	if(num_items(Items.Cactus) > amount):
		return
	clear()
	
	#Setting the limit of cactuses to farm
	num = num_items(Items.Cactus) + amount
	needed = num * 2**(num_unlocked(Unlocks.Cactus) - 1)
	
	#Farming nessassiry pumpkins
	
	if(num_unlocked(Unlocks.Expand) == 1):	# special case for evil 1x3 world
		Pumpkin_Farming(needed * 2)
	else:
		#farms less pumpkins because optimal cacti gain
		Pumpkin_Farming((needed * 2)/(get_world_size()**2) + 3*get_world_size()**2)
	
	#Main loop
	while(num_items(Items.Cactus) < num):
		
		clear()
		harvest()
		
	
		#Planting cactuses
		for i in range(get_world_size()):
			for j in range(get_world_size()):
				if get_ground_type() != Grounds.Soil:
					till()
				plant(Entities.Cactus)
				move(North)
			move(East)
		
		# Checks columns
		for i in range(get_world_size()):
			ycolumn = False
			last_measure = measure()
			while ycolumn == False:
				ycolumn = True
				last_measure = measure()
				for y in range(get_world_size()):
					if measure() > last_measure:
						last_measure = measure()
					elif measure() < last_measure:
						swap(South)
						last_measure = measure()
						ycolumn = False
					move(North)
			move(East)
		
		#Returns to the first tile
		while get_pos_x() != 0:
			move(West)
		while get_pos_y() != 0:
			move(South)
			
		# Checks rows	
		for i in range(get_world_size()):
			xrow = False
			last_measure = measure()	
			while xrow == False:
				xrow = True
				last_measure = measure()
				for x in range(get_world_size()):
					if measure() > last_measure:
						last_measure = measure()
					elif measure() < last_measure:
						swap(West)
						last_measure = measure()
						xrow = False
					move(East)
			move(North)	
	
		#Returns to the first tile
		while get_pos_x() != 0:
			move(West)
		while get_pos_y() != 0:
			move(South)
				
		if(get_world_size() == 1 and num_unlocked(Unlocks.Speed) >= 4):
			do_a_flip()	
		harvest()

#farms Items.Weird_Substance
def Substance_Farming(amount):
	
	if(num_items(Items.Weird_Substance) > amount):
		return
	clear()
	
	
	while(num_items(Items.Weird_Substance) < amount):	# farms a goal number of Weird_Substance
		#Planting trees
		if(get_pos_x() % 2 == 0): #Plants trees first
			for j in range(get_world_size()):
				if(get_pos_y() % 2 == 0):
					plant(Entities.Tree)
				else:
					plant(Entities.Bush)
				use_item(Items.Fertilizer)
				move(North)
		else: #Plants bushes first
			for j in range(get_world_size()):
				if(get_pos_y() % 2 == 0):
					plant(Entities.Bush)
				else:
					plant(Entities.Tree)
				use_item(Items.Fertilizer)
				move(North)

		
		#Harvesting trees
		while(num_items(Items.Weird_Substance) < amount):
			for i in range(get_world_size()): #Moves East for world size
				for j in range(get_world_size()): #Moves North for world size
					if(num_items(Items.Weird_Substance) >= amount): #Checks if it has hit the limit
						return 
					if(can_harvest()): #Harvesting
						if(get_entity_type() == Entities.Tree):
							harvest()
							plant(Entities.Tree)
						else:
							harvest()
							plant(Entities.Bush)
						use_item(Items.Fertilizer)
					move(North)
				if(can_harvest()): #Harvesting
					if(get_entity_type() == Entities.Tree):
							harvest()
							plant(Entities.Tree)
					else:
						harvest()
						plant(Entities.Bush)
					use_item(Items.Fertilizer)

#farms Items.Gold
def Gold_farming(amount):
	
	if(num_items(Items.Gold) > amount):
		return
	
	Substance_Farming(amount/(0.5*get_world_size()) ) #farms necessary substance to do mazes
	
	clear()
	
	#so we can call directions by number: 0,1,2,3 and use math to move around!
	directions=[North, East, South, West]
	
	#If not already in a maze, start one.
	if get_entity_type() != Entities.Hedge and get_entity_type() != Entities.Treasure:
		harvest()
		plant(Entities.Bush)
		substance = get_world_size() * 2**(num_unlocked(Unlocks.Mazes) - 1)
		use_item(Items.Weird_Substance, substance)
					
	#initially we don't know where the treasure spawned    
	goalx, goaly = None, None	
	
	while num_items(Items.Gold) < amount:
		#A tuple, where the first value is itself a list of tuples: (distance to treasure, direction), 
		#and the second value in the outer tuple is the opposite direction for backtracking purposes
		tree = [([(random(),0),(random(),1),(random(),2),(random(),3)],None)] #filler values prior to first treasure find
		x, y = get_pos_x(), get_pos_y()
		visited = {(x, y)}
		
		while get_entity_type() != Entities.Treasure:
			back = tree[-1][1]
			direction = None
			while len(tree[-1][0]) > 0:
				bestdir = min(tree[-1][0]) #grabs direction giving closest Euclidean distance to treasure
				tree[-1][0].remove(bestdir)                
				direction = bestdir[1] #just grab the direction
				
				if not move(directions[direction]):
					direction=None #move to next option
				else: #moved successfully, get out of loop
					break
			if direction == None: #exhausted direction options, remove this branch from the tree and backtrack
				tree.pop()					   
				move(directions[back]) 
				x = x + (-back + 2)*(back % 2) #If back is 1 or 3 (i.e. East or West) this will add 1 or subtract 1
				y = y + (-back + 1)*((back+1) % 2) #If back is 0 or 2 (i.e. North or South) this will add 1 or subtract 1              
			else:
				#already moved, update x and y to new location
				x = x + (-direction + 2)*(direction % 2) 
				y = y + (-direction + 1)*((direction+1)%2) 
				visited.add((x, y))
				
				#make new tree branch including the distance to treasure from each valid direction option
				new_directions = [0, 1, 2, 3]
				new_directions.remove((direction + 2) % 4) #remove opposite
				new_tree_item = []
								
				for i in range(len(new_directions)):
					potential_direction = new_directions[i]
					tempnewx = x + (-potential_direction + 2)*(potential_direction % 2)
					tempnewy = y + (-potential_direction + 1)*((potential_direction + 1) % 2)                     
					if not (tempnewx, tempnewy) in visited:
						if goalx == None:
							new_tree_item.append((random(), potential_direction))
						else:
							#include the Euclidean distance between potential new point and the treasure for optimizing choice later
							new_tree_item.append((((tempnewx - goalx)**2 + (tempnewy - goaly)**2)**(1/2), potential_direction))
				tree.append((new_tree_item, (direction + 2) % 4)) # direction + 2 is the opposite direction, mod 4 to wrap.
		
		if measure() == None: #hit recycle limit
			harvest()
			if get_entity_type() != Entities.Hedge and get_entity_type() != Entities.Treasure:
				harvest()
				plant(Entities.Bush)
				substance = get_world_size() * 2**(num_unlocked(Unlocks.Mazes) - 1)
				use_item(Items.Weird_Substance, substance)
			break
		else:
			goalx, goaly = measure()
			john = 1
			while get_entity_type() == Entities.Treasure:
				
				if 	john < 300:
					substance = get_world_size() * 2**(num_unlocked(Unlocks.Mazes) - 1)
					use_item(Items.Weird_Substance, substance)
					john += 1
				elif john == 300:
					harvest()
					if get_entity_type() != Entities.Hedge and get_entity_type() != Entities.Treasure:
						harvest()
						plant(Entities.Bush)
						substance = get_world_size() * 2**(num_unlocked(Unlocks.Mazes) - 1)
						use_item(Items.Weird_Substance, substance)
		
		
#Farms Items.Bone
def Bone_Farming(amount):
	
	harvest()
	clear()
	
	#Setting the limit of cactuses to farm
	num = num_items(Items.Bone) + amount
	needed = num * 2**(num_unlocked(Unlocks.Dinosaurs) - 1)
	
	#Farming necessary cactus
	Cactus_Farming((amount * 2)/get_world_size() + 3*get_world_size()**2)
	harvest()
	clear()
	
	#Setting world size
	world_size = get_world_size()
	if world_size % 2 == 1:
		set_world_size(world_size - 1)
		world_size -= 1
	
	#Main loop
	while(num_items(Items.Bone) < num):
		
		if(get_pos_x() != 0): #Resets x position
			move(West)
		if(get_pos_y() != 0): #Resets y position
			move(South)
		change_hat(Hats.Dinosaur_Hat)
		
		for i in range(get_world_size()**2): #Loops until max size
			while(get_pos_y() != get_world_size() - 1): #Moves to the top
				if(not move(North)):
						break
			if(not move(East)):
						break
			while(get_pos_y() != 0): #Moves back and forth for the rest of map 		
				for i in range(get_world_size() - 2):
					if(not move(East)):
						break
				move(South)
				for i in range(get_world_size() - 2):
					if(not move(West)):
						break
				if(not move(South)):
						break
				
			move(West) #Returns to starting space
		
		change_hat(Hats.Straw_Hat) #Ends path
		
		
		
		
		
		
		
		
		
		