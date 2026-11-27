'''
input: 
undirected graph of n nodes
labeled 0 to n-1
you are given an integer n and array edges  

output: number of connected components in the graph


constraints:
'''

class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        
        size = [1] * n
        parent = [i for i in range(n)]

        def find(x):
            while parent[x] != x:
                parent[x] = parent[parent[x]]
                x = parent[x]
            
            return x

        def union(a,b):

            findA = find(a)
            findB = find(b)

            if findA == findB:
                return
            
            if size[findA] < size[findB]:
                findA, findB = findB, findA
            
            parent[findB] = findA
            
            size[findA] +=  size[findB]


        for edge in edges:
            union(edge[0],edge[1])
        
        print(parent)
        
        return len(set(find(i) for i in range(n)))


        