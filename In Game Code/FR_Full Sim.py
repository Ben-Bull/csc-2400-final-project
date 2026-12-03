#Main sim stuff
filename = "Algorithm_Full_Run"
sim_unlocks = {}
sim_items = {}
sim_globals = {}
seed = 0
speedup = 256

clear()
time = leaderboard_run(Leaderboards.Fastest_Reset, filename, speedup)
#time = simulate(filename, sim_unlocks, sim_items, sim_globals, seed, speedup)
quick_print(time)