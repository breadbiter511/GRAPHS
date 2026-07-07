class Graph: # graphs are used to represent the relations amongst objects
    def __init__(self):
        self.adj = {}
    
    def add_relation(self,person1,person2):
        if person1 not in self.adj:
            self.adj[person1] = []
        if person2 not in self.adj:
            self.adj[person2] = []
        self.adj[person1].append(person2)
        self.adj[person2].append(person1)

    def show_graph(self):
        for person, friends in self.adj.items():
            print(f"{person} has a parent/child relationship with {',and '.join(friends)}")

#////////////////////E/X/A/M/P/L/E/S//////////////////////
g = Graph()
g.add_relation("child","father")
g.add_relation("child","mother")
g.add_relation("father","grandfather")
g.add_relation("father","grandmother")

g.show_graph()