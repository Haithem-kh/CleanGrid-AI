class Cellule : 

    def __init__(self , x , y , capacite = 31):
        self.x = x
        self.y = y
        self.capacite = capacite
        self.salete = 0.0
        self.agents = []

    def is_disponible(self) : 
        if len(self.agents) < self.capacite : 
            return True
        else : 
            return False 
        
    def ajout_agent(self , agent) : 
        if self.is_disponible() : 
            self.agents.append(agent)
            return True
        return False
        
    def retrait_agent(self,agent) : 
        if agent in self.agents : 
            self.agents.remove(agent) 

    def update_salete(self , variation) :
        self.salete = max( 0.0 , self.salete + variation)



    

    


