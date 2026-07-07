class Graph: # graphs are used to represent the relations amongst objects
    def __init__(self):
        self.adj = {}
    
    def add_relation(self,computer1,computer2):
        if computer1 not in self.adj:
            self.adj[computer1] = []
        if computer2 not in self.adj:
            self.adj[computer2] = []
        self.adj[computer1].append(computer2)
        self.adj[computer2].append(computer1)

    def show_graph(self):
        for computer, computers in self.adj.items():
            print(f"{computer} is connected to {',aswell as '.join(computers)}")

#////////////////////E/X/A/M/P/L/E/S//////////////////////
g = Graph()
g.add_relation("computer A","computer B")
g.add_relation("computer B","computer C")
g.add_relation("computer C","computer A")
g.add_relation("computer D","computer A")
g.add_relation("computer E","computer D")



g.show_graph()