import random
from cellule import Cellule
from agent import Agent
class Grille : 

    def __init__(self , taille = 5 , nb_agent = 50 , capacite_cell = 31) : 
        self.taille = taille 
        self.grille = [[Cellule(i,j,capacite=capacite_cell) for j in range (taille)] for i in range (taille)]
        self.agents = []
        self.cycle = 0

        liste_role = ["etudiant", "enseignant", "menage"]
        proba_roles = [0.5, 0.35, 0.15]
        for i in range (nb_agent) : 
            visited = False 
            while not visited : 
                role = random.choices(liste_role,proba_roles,k=1)[0]
                x = random.randint(0 , taille - 1)
                y = random.randint(0 , taille - 1)
                cell = self.grille[x][y]
                if cell.is_disponible() : 
                    agent = Agent(i , x , y , role)
                    cell.ajout_agent(agent)
                    self.agents.append(agent)
                    visited = True

    def salete_avg(self) : 
        somme = sum(cell.salete for row in self.grille for cell in row) 
        return somme / (self.taille ** 2)

    def matrice_salete(self):
        return [[self.grille[i][j].salete for j in range(self.taille)] for i in range(self.taille)]
    
    def matrice_agents(self):
        return [[len(self.grille[i][j].agents) for j in range(self.taille)] for i in range(self.taille)]

    def agents_par_role(self):
        stats = {}
        for agent in self.agents:
            stats[agent.role] = stats.get(agent.role, 0) + 1
        return stats

    def cycle(self) : 
        for agent in self.agents : 
            agent.agir(self.grille)
        self.cycle += 1 




