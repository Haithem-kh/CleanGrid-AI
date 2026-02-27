import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from grille import Grille 

TAILLE = 5
NB_AGENTS = 50
CAPACITE_CELL = 5
CYCLES = 20


g = Grille(taille=TAILLE, nb_agent=NB_AGENTS, capacite_cell=CAPACITE_CELL)

print("\nNombre d'agents par cellule (État initial) :")
for row in g.matrice_agents():
    print(row)

actions_salir = {"etudiant": [], "enseignant": [], "menage": []}
actions_nettoyer = {"etudiant": [], "enseignant": [], "menage": []}

salete_moyenne_par_cycle = []

for cycle in range(CYCLES):
    for agent in g.agents:
        agent.agir(g.grille)

    salete_moyenne_par_cycle.append(g.salete_avg())
    compteur_salir = {"etudiant": 0, "enseignant": 0, "menage": 0}
    compteur_nettoyer = {"etudiant": 0, "enseignant": 0, "menage": 0}

    for agent in g.agents:
        if agent.last_action == "salir":
            compteur_salir[agent.role] += 1
        elif agent.last_action == "nettoyer":
            compteur_nettoyer[agent.role] += 1

    for role in compteur_salir:
        actions_salir[role].append(compteur_salir[role])
        actions_nettoyer[role].append(compteur_nettoyer[role])

print("\n=== État final après", CYCLES, "cycles ===")
print("Saleté moyenne finale :", g.salete_avg())
print("Matrice finale de saleté :")
for row in g.matrice_salete():
    print(row)
print("\nNombre d'agents par cellule (État final) :")
for row in g.matrice_agents():
    print(row)


plt.figure(figsize=(10, 5))
plt.plot(range(CYCLES), salete_moyenne_par_cycle, color='black')
plt.title("Évolution de la saleté moyenne par cycle")
plt.xlabel("Cycle")
plt.ylabel("Saleté moyenne")
plt.grid(True)
plt.show()


fig, axs = plt.subplots(2, 1, figsize=(12, 10), sharex=True)


for role in actions_salir:
    axs[0].plot(range(CYCLES), actions_salir[role], marker='.', linestyle='-', label=role)
axs[0].set_title("Actions 'salir' par rôle")
axs[0].set_ylabel("Nombre d'actions")
axs[0].legend()
axs[0].grid(True)


for role in actions_nettoyer:
    axs[1].plot(range(CYCLES), actions_nettoyer[role], marker='x', linestyle='--', label=role)
axs[1].set_title("Actions 'nettoyer' par rôle")
axs[1].set_xlabel("Cycle")
axs[1].set_ylabel("Nombre d'actions")
axs[1].legend()
axs[1].grid(True)

plt.show() 


actions_total_salir = [sum(actions_salir[role][c] for role in actions_salir) for c in range(CYCLES)]
actions_total_nettoyer = [sum(actions_nettoyer[role][c] for role in actions_nettoyer) for c in range(CYCLES)]

import numpy as np
bar_width = 0.4
indices = np.arange(CYCLES)

plt.figure(figsize=(12, 6))
plt.bar(indices, actions_total_salir, width=bar_width, color='red', label='Salir')
plt.bar(indices + bar_width, actions_total_nettoyer, width=bar_width, color='green', label='Nettoyer')


plt.title("Nombre d'actions par cycle")
plt.xlabel("Cycle")
plt.ylabel("Nombre d'actions")
plt.xticks(indices + bar_width / 2, indices)
plt.legend()
plt.grid(axis='y')
plt.show()


matrice = np.array(g.matrice_salete())
plt.figure(figsize=(6, 5))
sns.heatmap(matrice, annot=True, fmt=".1f", cmap="YlOrBr")
plt.title("Heatmap de saleté finale par cellule")
plt.show()

