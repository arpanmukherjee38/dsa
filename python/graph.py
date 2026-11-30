class Graph:
    def __init__(self,V):
        self.V = V
        self.l = [[] for _ in range(self.V)]
        
    def add_edge(self,u,v):
        self.l[u].append(v)
        self.l[v].append(u)
        
    def printAdjacencyList(self):
        for i in range(self.V):
            print(f"{i}:",end=" ")
            for neigh in self.l[i]:
                print(neigh,end=" ")
            print()
    
    
if __name__ == "__main__":
    g =Graph(5)
    g.add_edge(0,1)
    g.add_edge(1, 2)
    g.add_edge(1, 3)
    g.add_edge(2, 3)
    g.add_edge(2, 4)
    g.printAdjacencyList()
    
    