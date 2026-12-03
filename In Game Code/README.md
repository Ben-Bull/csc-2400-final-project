# Using these files:

1. Close the game
2. Download whatever files you need
3. open `\AppData\LocalLow\TheFarmerWasReplaced\TheFarmerWasReplaced\Saves\Save0`
4. drop the files in that folder
5. restart your game, and they will show up stacked all on top of each other in the middle of your farm

# If you want to use the code to farm the resource normally:

download `FR_Functions.py` and call `FR_Functions.[crop]_Farming([amount that you want])`
The code will adapt to world size, as well as crop levels.

# If you want to Simulate:

1. download `FR_Functions.py` and also the 2 files `FR_[crop]_Farming.py` and `Sim_For_[crop].py`
2. Run the `Sim_For_[crop].py` file in game
3. Open the in game info panel, scroll to the bottom, and open the Output window
4. The output window has the number output from the simulation
5. if the output file fills up, it will tell you to click the `output.txt` to open it in notepad to see the whole output.

# To run the Full Reset 
1. download `FR_Functions.py`, `Algorithm_Full_Run.py`, and `FR_Full Sim.py`
2. The `Algorithm_Full_Run.py` file already has the A* algorithm path loaded
3. If you want to change the path, replace the contents of the `steps []` array with the contents of the files: `Astar path.py`, `brute force path.py`, or `genetic path.py`
