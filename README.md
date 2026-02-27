# CleanGrid-AI

Multi-Agent Simulation Environment to study dirt dynamics and emergent cleaning behavior in a grid world.

## Project description

CleanGrid-AI models agents with probabilistic behaviors (students, teachers, and cleaning staff) moving across a grid of cells that accumulate or lose "dirt". The simulation demonstrates how simple local rules and agent interactions produce global patterns in cleanliness over time.

Technologies: Python, NumPy, matplotlib, seaborn, random

## Features

- Multi-agent grid environment
- Role-based probabilistic behaviors (etudiant, enseignant, menage)
- Per-cell dirt accumulation and cleaning
- Visualization of dirt heatmap and action counts per cycle

## Files

- `agent.py` — Agent class with behavior logic
- `cellule.py` — Cell class (capacity, dirt level, agents list)
- `grille.py` — Grid and simulation state
- `main.py` — Example runner that runs the simulation and shows plots

## Requirements

Install dependencies with:

```bash
pip install -r requirements.txt
```

Recommended Python: 3.8+

## Usage

Run the simulation from the project root:

```bash
python main.py
```

Configuration constants are defined at the top of `main.py`:

- `TAILLE` — grid size (int)
- `NB_AGENTS` — number of agents
- `CAPACITE_CELL` — capacity per cell
- `CYCLES` — number of simulation cycles

Adjust these values to experiment with different densities and dynamics.

## Example outputs

- A line plot of average dirt per cycle
- Plots showing counts of `salir` and `nettoyer` actions by role
- Final heatmap of cell dirt

## Tips for repository

- Use the repository name `CleanGrid-AI` and description: "Multi-Agent Simulation Environment for studying dirt dynamics and emergent behavior."
- Add a short `LICENSE` (MIT) if publishing publicly.
- Consider adding command-line flags to `main.py` to save figures non-interactively.

## GitHub push (example)

```bash
git init
git add .
git commit -m "Initial import: CleanGrid-AI simulation"
git branch -M main
git remote add origin https://github.com/<your-username>/CleanGrid-AI.git
git push -u origin main
```

Replace `<your-username>` with your GitHub username.

## Contact

Maintainer: update README with your name or GitHub handle.
