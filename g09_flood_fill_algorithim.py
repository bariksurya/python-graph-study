'''
image = [[1,1,1],
         [1,1,0],
         [1,0,1]]
sr = 1, sc = 1, newColor = 2

output 
[[2,2,2],
 [2,2,0],
 [2,0,1]]
'''

class FloodFillAlgorithim:
    def floodfill(self,image,sr,sc,newColor):
        iniColor = image[sr][sc]
        ans = image
        delRow = [-1, 0, +1, 0]
        delCol = [0, +1, 0, -1]
        self.dfs(sr,sc,ans,image,newColor,delRow,delCol,iniColor)
        return ans

    def dfs(self, row, col, ans, image, newColor, delRow, delCol, iniColor):
        ans[row][col] = newColor # change the selected node to newColor ,
        n = len(image)
        m = len(image)
        for i in range(4):
            nrow = row + delRow[i]
            ncol = col + delCol[i]
            if (0 <= nrow < n and 0 <= ncol < m and image[nrow][ncol] == iniColor and ans[nrow][ncol] != newColor) :
                self.dfs(nrow,ncol,ans,image,newColor,delRow,delCol,iniColor)


image = [[1,1,1],
         [1,1,0],
         [1,0,1]]
sr = 1
sc = 1
newColor = 2
print(FloodFillAlgorithim().floodfill(image,1,1,2))