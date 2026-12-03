def Substance_Farming(goal):
	
	harvest()
	clear()
	
	
	while(num_items(Items.Weird_Substance) < goal):	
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
			#move(East)	
		
		#Harvesting trees
		while(num_items(Items.Weird_Substance) < goal):
			for i in range(get_world_size()): #Moves East for world size
				for j in range(get_world_size()): #Moves North for world size
					if(num_items(Items.Weird_Substance) >= goal): #Checks if it has hit the limit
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
				#move(East)

def run_maze():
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
						
	Substance_Farming(amount/(0.5*get_world_size()) )

clear()
run_maze()
quick_print(num_items(Items.Gold))