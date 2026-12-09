class BikeAndThePath:
    n=4
    def findPath(self,maze,row,col,path):
        if row<0 or col<0 or row>=self.n or col>=self.n:  #out of bounds
            return False
        if maze[row][col]==0:
            return False
        if row==self.n-1 and col==self.n-1: #reached dest [n-1,n-1]
            print(path)
            return True
        maze[row][col]=0 # To tell its visited
        #Going down
        if self.findPath(maze,row+1,col,path+"D"):
            return True
        #Right
        if self.findPath(maze,row,col+1,path+"R"):
            return True
        maze[row][col]=1
        return False

#Main
maze=[[1,0,0,0],[1,1,0,1],[0,1,0,0],[1,1,1,1]]
obj=BikeAndThePath()
obj.findPath(maze,0,0,"")