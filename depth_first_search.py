import numpy as np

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

#DFS implementation

(visited,parent) = ({},{})

def DFSInitialization(AMat):
    (rows,cols) = AMat.shape
    for i in range(rows):
        visited[i] = False
        parent[i] = -1
    return

def DFS(AMat,v):
    visited[v] = True
    
    for k in neighbors(AMat,v):
        if (not visited[k]):
            parent[k] = v
            DFS(AMat,k)
            
    return (visited,parent)

#we can do it through adjacency list similar to BFS