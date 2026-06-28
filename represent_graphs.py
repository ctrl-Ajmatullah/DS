import numpy as np
edges = [
    (0,1), (0,4), (1,2), (2,0), (3,4), (3,6), (4,0),
    (4,3), (4,7), (5,3), (5,7), (6,5), (7,4), (7,8),
    (8,5), (8,9), (9,8)
    
]


A = np.zeros(shape=(10,10))

for (i,j) in edges:
    A[i][j] = 1
    
def neighbors(mat,i):
    nghbrs = []
    (rows,cols) = mat.shape
    
    for j in range(cols):
        if mat[i][j] == 1:
            nghbrs.append(j)
    return nghbrs

#Adjacency list representation

adjacency_list = {}

for i in range(10):
    adjacency_list[i] = neighbors(A,i)
    
print(adjacency_list)

print(f"The nghbrs of the 8th node are {neighbors(A,7)}")

