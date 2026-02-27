import random
class Agent : 

    def __init__(self , id , x , y , role = "etudiant") : 
        self.id = id 
        self.x = x 
        self.y = y 
        self.role = role
        self.last_action = None
    
    def cellule_info(self , grille) : 
        cell = grille[self.x][self.y]
        return cell.salete , len(cell.agents) , cell.agents
    
    def action(self , grille) : 
        salete , nb_agents , agent_voisins = self.cellule_info(grille)

        if self.role == "etudiant":
            salir = 0.4            
            nettoyer = 0.1            
            deplacer = 0.2
        elif self.role == "enseignant":
            salir = 0.1            
            nettoyer = 0.5       
            deplacer = 0.2
        elif self.role == "menage":
            salir = 0.0            
            nettoyer = 0.9         
            deplacer = 0.1
        else:
            salir = 0.2            
            nettoyer = 0.2         
            deplacer = 0.2
        
        p_salir = salir + 0.05 * (salete / (salete + 1))
        p_nettoyer = nettoyer + 0.1 * (1 / (salete + 1))
        p_deplacer = deplacer

        action_voisin = []
        for agent in agent_voisins :
            if agent != self and agent.last_action != None : 
                action_voisin.append(agent.last_action) 

        if action_voisin : 
            if action_voisin.count("nettoyer") > action_voisin.count("salir") : 
                p_nettoyer += 0.05
                p_salir -= 0.05
            elif action_voisin.count("salir") > action_voisin.count("nettoyer") : 
                p_nettoyer -= 0.05
                p_salir += 0.05

        total = p_deplacer + p_salir + p_nettoyer
        p_rien = 1 - total
        p_salir = p_salir / total
        p_nettoyer = p_nettoyer / total
        p_deplacer = p_deplacer / total

        choix = random.random()
        if choix < p_salir : 
            return "salir"
        elif choix < p_salir + p_nettoyer : 
            return "nettoyer"
        elif choix < p_salir + p_nettoyer + p_deplacer + p_rien : 
            return "deplacer"
        else : 
            return "rien"
        
    
    def agir(self , grille) : 
        action = self.action(grille)
        cell = grille[self.x][self.y]
        if action == "salir" : 
            cell.update_salete(+1)
        elif action == "nettoyer" : 
            cell.update_salete(-1)
        elif action == "deplacer" : 
            self.deplacer(grille)

        self.last_action = action


    def deplacer(self , grille) : 
        taille = len(grille)
        directions = []
        if self.x > 0 : 
            directions.append((-1,0)) #haut
        if self.x < taille-1 : 
            directions.append((1,0)) #bas
        if self.y > 0:
            directions.append((0, -1)) #gauche
        if self.y < taille - 1:
            directions.append((0, 1)) #droite 
        if not directions : 
            return
        
        dx, dy = random.choice(directions)
        xx = self.x + dx
        yy = self.y + dy
        if grille[xx][yy].is_disponible() : 
            grille[self.x][self.y].retrait_agent(self)
            self.x = xx 
            self.y = yy 
            grille[xx][yy].ajout_agent(self)




