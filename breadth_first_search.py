import numpy as np

class Queue:
    def __init__(self):
        self.queue = []
        
    def is_empty(self):
        return (self.queue == [])
    
    def addq(self,v):
        self.queue.append(v)
        
    def delq(self):
        v = None
        if not self.is_empty():
            v = self.queue[0]
            self.queue = self.queue[1:]
        return v
    
    def __str__(self):
        return str(self.queue)


edges = [
    (0,1), (0,4), (1,2), (2,0), (3,4), (3,6), (4,0),
    (4,3), (4,7), (5,3), (5,7), (6,5), (7,4), (7,8),
    (8,5), (8,9), (9,8)
    
]


AMat = np.zeros(shape=(10,10))

for (i,j) in edges:
    AMat[i][j] = 1
    
    
def neighbors(Amat,j):
    (rows,cols) = Amat.shape
    nghbrs = []
    for r in range(rows):
        if Amat[j][r] == 1:
            nghbrs.append(r)
    return nghbrs
        
        
        
#REACHABILITY IMPLEMENTATION
            

# AMat is the adjacency matrix
# v is the starting vertex

(rows,cols) = AMat.shape
def BFS(AMat,v):
    
    visited = {}
    for i in range(rows):
        visited[i] = False
        
    q = Queue()
    
    visited[v] = True
    q.addq(v)
    
    while (not q.is_empty()):
        j = q.delq()
        for k in neighbors(AMat,j):
            if (not visited[k]):
                visited[k] = True
                q.addq(k)
    return visited

#LEAST PATH IMPLEMENTATION

AList = {}
for r in range(rows):
    AList[r] = neighbors(AMat,r)

def BFSLeastPath(AList,v):
    (visited,parent) = ({},{})
    
    for i in range(rows):
        visited[i] = False
        parent[i] = -1
        
    q = Queue()
    
    visited[v] = True
    q.addq(v)
    while (not q.is_empty()):
        j = q.delq()
        for k in AList[j]:
            if (not visited[k]):
                visited[k] = True
                parent[k] = j
                q.addq(k)
            
    return (visited,parent)

#RECORD DISTANCE

def BFSLeastPathLevel(AList,v):
    (level,parent) = ({},{})
    
    for i in range(rows):
        level[i] = -1
        parent[i] = -1
        
    q = Queue()
    
    level[v] = 0
    q.addq(v)
    while (not q.is_empty()):
        j = q.delq()
        for k in AList[j]:
            if (level[k] == -1):
                level[k] = level[j]+1
                parent[k] = j
                q.addq(k)
            
    return (level,parent)

