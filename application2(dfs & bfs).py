# Connectivity Check!

import numpy as np
edges = [
    (0,1), (0,4), (1,2), (2,0), (3,4), (3,6), (4,0),
    (4,3), (4,7), (5,3), (5,7), (6,5), (7,4), (7,8),
    (8,5), (8,9), (9,8)  
]


AMat = np.zeros(shape=(10,10))

for (i,j) in edges:
    AMat[i][j] = 1
    
def neighbors(AMat,i):
    nghbrs = []
    (rows,cols) = AMat.shape
    
    for j in range(cols):
        if AMat[i][j] == 1:
            nghbrs.append(j)
    return nghbrs

AList = {}
for i in range(10):
    AList[i] = neighbors(AMat,i)
    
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
    
    
(rows,cols) = AMat.shape
def BFSList(AList,v):
    
    visited = {}
    for i in AList.keys():
        visited[i] = False
        
    q = Queue()
    
    visited[v] = True
    q.addq(v)
    
    while (not q.is_empty()):
        j = q.delq()
        for k in AList[j]:
            if (not visited[k]):
                visited[k] = True
                q.addq(k)
    return visited


def components(AList):
    component = {}
    
    for i in AList.keys():
        component[i] = -1
        
    (compid, seen) = (0, 0)
    
    while seen <= max(AList.keys()):
        startv = min([i for i in AList.keys() if component[i]==-1])
        visited = BFSList(AList,startv)
        for i in visited.keys():
            if visited[i]:
                seen += 1
                component[i] = compid
        compid += 1
    return (component)

print(components(AList))