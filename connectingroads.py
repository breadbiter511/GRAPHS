class Graph: # graphs are used to represent the relations amongst objects
    def __init__(self):
        self.adj = {}
    
    def add_relation(self,city1,city2):
        if city1 not in self.adj:
            self.adj[city1] = []
        if city2 not in self.adj:
            self.adj[city2] = []
        self.adj[city1].append(city2)
        self.adj[city2].append(city1)

    def show_graph(self):
        for person, citys in self.adj.items():
            print(f"{person} is nearby to {',and '.join(citys)}")

#////////////////////E/X/A/M/P/L/E/S//////////////////////
g = Graph()
g.add_relation("london","liverpool")
g.add_relation("liverpool","hounslow")
g.add_relation("hounslow","chelsea")
g.show_graph()