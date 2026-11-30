# Algorithmic Optimization of The Farmer Was Replaced()
Group project for CSC2400 (Design of Algorithms)

### Project Overview
Briefly describe the computational problem, its inputs and outputs, and what makes
a solution optimal.
The problem we are trying to solve is how to most efficiently complete the game "The Farmer Was Replaced()" using a "Full Reset" run of the game. To summarize, the game gives you a shell to work with and you are tasked to completely code and automate a robot to harvest crops to upgrade itself and eventually win by unlocking a leaderboard node. Initially, this was an NP-hard problem, as there were way too many moving parts and most of us were not familiar with the game. Ultimately, our problem was simplified down to just the upgrade tree, which will be represented by a weighted undirected graph, with weights being dynamically adjusted based on prior upgrades.

An input looks like a set of valid upgrades in the tree. If an input skips a node, it is an invalid upgrade. There are fourteen required nodes and twenty optional nodes for completion, so an input is between lengths 14 and 34.

An output will look like the time it takes to complete the game using a predefined set of code within the game. An optimized solution will have the best possible time, and that will be found using our algorithms.

### In-Progress Documents
In-game Optimization Spreadsheet: https://docs.google.com/spreadsheets/d/1PI8f8Hs-sWApmiEnL6VNyektc-77cWffpSFwHtN0xAE/edit?usp=sharing

### Team Members
- Ben Bull: Managing repo and documentation, genetic algo
- Jackson Phibbs: Game research and expertise (and hours of spreadsheet slop)
- Caelum Pitts: Brute force algo
- Hayden Queener: Presentation lead, A* algo

### Algorithms
Explain all three required algorithms:
1. **Brute Force:** How does it systematically explore possible solutions?    
    - The brute force algorithm is essentially a depth-first search where it will try
        to get to ending from every state and then buy a node or upgrade and repeat from
        the new state. This notably takes a very very long time with the amount of available
        nodes and upgrades, so when a state's solution path crosses the threshold of the
        already fastest solution path, it gives up and moves to the next state.

2. **Genetic Algorithm:** How are candidate solutions represented and evolved?
    - Candidate results are represented through a single-line response informing of the iteration count, if the path completes to the leaderboard, and the amount of ticks taken on the iteration. Each instance was crossed with another one partially if applicable and that result was slightly mutated to either go for a new node or ditch a node.
3. **A\*:** What algorithm did you choose, and how does it work on your
problem?

### Building and Running
To run this program, ensure Python is installed (the version used in this project is Python 3.14) and run the following from the root of the folder
```bash
    cd src
    python bruteforce.py
```

This project is run on Windows 11. In order to run this on Mac or Linux, the second command in line should be as follows:
```bash
    python3 bruteforce.py
```

### Example Input and Output
Input will be the tree file that we customized to our scenarios. Output is a series of upgrades given as the following: *insert*

### Experimental Results
Results are hosted in the GitHub repo under the results folder. Algorithms will be evaluated based on how quickly the applied path finishes a full reset of the game. The results of that will be entered into both the presentation and the "!results.txt" file in the results folder.

### Generative AI Statement:
Generative AI was utilized generally for debugging. If it was used in code elsewhere, it will be specified. None of the presentation materials or spreadsheets used AI generation.