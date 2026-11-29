'''
input: 
- int numcourses which represents the total courses you are required to take
- you are given an array prerequisites
- prerequisites[i] = [a,b] 
- this indicates that you must take course b first if you wanna take course a (dependency)

output: 
-return a valid ordering of courses you can take to finish all courses, 

- if there are many valid answers, return any of them, 

- if its not possible to finish all courses return an empty array.

constraints and edge cases:





1 -> 0


[0,1]

adj list


connect the edges

traverse the edges

loop through numbers in range of like numcourses


'''


class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:

        adjList = defaultdict(list)
        
        visited, cycle = set(), set()

        res = []

        for prereq in prerequisites:
            adjList[prereq[0]].append(prereq[1])


        def dfs(course):

            if course in cycle:
                return False

            if course in visited:
                return True
            
            cycle.add(course)
            
            for nei in adjList[course]:
                if dfs(nei) == False:
                    return False
            
            cycle.remove(course)
            visited.add(course)
            res.append(course)
    
        for i in range(numCourses):
            if dfs(i) == False:
                return []
    
        return res
            
            
        