''' 
leetcode 547

There are n cities. Some of them are connected, while some are not. If city a is connected directly with city b, and city b is connected directly with city c, then city a is connected indirectly with city c.
A province is a group of directly or indirectly connected cities and no other cities outside of the group.
You are given an n x n matrix isConnected where isConnected[i][j] = 1 
if the ith city and the jth city are directly connected, and isConnected[i][j] = 0 otherwise.
Return the total number of provinces. 

Input: isConnected = [[1,1,0],[1,1,0],[0,0,1]]
Input: isConnected = [[1,0,0],[0,1,0],[0,0,1]]

'''

def find_circle_num(isConnected):

    n = len(isConnected) # number of nodes 3 
    vis = [False] * n # create a visited array to be tracked as true once the particular node is visited - 3

    def dfs(node):
        vis[node] = True
        for j in range(n):
            if isConnected[node][j] == 1 and not vis[j]:
                dfs(j)

    count = 0

    for i in range(n):
        if not vis[i]:
            count += 1
            dfs(i)

    return count

isConnected = [[1,1,0],[1,1,0],[0,0,1]]
print(find_circle_num(isConnected))

assert find_circle_num([[1,1,0],[1,1,0],[0,0,1]]) == 2
assert find_circle_num([[1,0,0],[0,1,0],[0,0,1]]) == 3
print("All tests passed")

'''
Time Complexity = O(n3)
Space Complexity = O(n)
'''
