import numpy as np
edges = [
    (0, 1), (0, 2), (0, 3), (1, 4), (1, 5),
    (2, 5), (2, 6), (3, 6), (4, 7), (5, 7), (6, 7) 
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

def longestPath(AList):
    (indegree, lpath) = ({}, {})
    
    for u in AList.keys():
        (indegree[u], lpath[u]) = (0, 0)
        
    for u in AList.keys():
        for v in AList[u]:
            indegree[v] = indegree[v] + 1
            
    zerodegreeq = Queue()
    for u in AList.keys():
        if indegree[u] == 0:
            zerodegreeq.addq(u)
            
    while (not zerodegreeq.is_empty()):
        j = zerodegreeq.delq()
        #indegree[j] = indegree[j] - 1
        
        for k in AList[j]:
            indegree[k] = indegree[k] - 1
            lpath[k] = max(lpath[k], lpath[j]+1)
            
            if indegree[k] == 0:
                zerodegreeq.addq(k)
                
    return indegree,lpath

print(longestPath(AList))
    
    