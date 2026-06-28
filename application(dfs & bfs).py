#Non Tree Edge claculation which forms cycle in the graph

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

AList = {}
for r in range(10):
    AList[r] = neighbors(AMat,r)

(visited,pre,post) = ({},{},{})
def DFSInitialization(AList):
    for i in AList.keys():
        visited[i] = False
        (pre[i], post[i]) = (-1, -1)
    return

def DFSPrePost(AList,v,count):
    visited[v] = True
    
    pre[v] = count
    count += 1
    
    for k in AList[v]:
        if (not visited[k]):
            count = DFSPrePost(AList,k,count)
    post[v] = count
    count += 1
    return count

#We can do it for different components of the graph(Disconnected graph)!
    