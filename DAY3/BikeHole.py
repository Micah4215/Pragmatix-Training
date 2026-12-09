# Same as PathFind.py bt all 4 directions

class holes:
    n = 4
    def findpath(self, maze, row, column, path):
        # 1. Check out-of-bounds or blocked/visited cell (0)
        if row < 0 or column < 0 or row >= self.n or column >= self.n:
            return False
        if maze[row][column] == 0:
            return False
        
        # 2. Check if destination is reached
        if row == self.n - 1 and column == self.n - 1:
            print("Path found:", path)
            return True
        
        # 3. Mark current cell as visited so we don't go in circles
        maze[row][column] = 0
        
        # 4. Explore all 4 directions: Down, Left, Right, Up
        if self.findpath(maze, row + 1, column, path + "D"):
            return True
        if self.findpath(maze, row, column - 1, path + "L"):
            return True
        if self.findpath(maze, row, column + 1, path + "R"):
            return True
        if self.findpath(maze, row - 1, column, path + "U"):
            return True
        
        # 5. Backtrack: unmark cell if no path works from here
        maze[row][column] = 1
        return False

# Example maze requiring Up/Left movements to reach the end
maze=[[1,0,0,0],
      [1,1,0,1],
      [0,1,0,0],
      [1,1,1,1]]

obj = holes()
print(obj.findpath(maze, 0, 0, ""))