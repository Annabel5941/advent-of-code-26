import math
import numpy as np

with open("day6input.txt", "r") as f:
    lines = f.readlines()

graph = {}

#add nodes/edges to graph
for line in lines:
    #separate values
    vals = line.strip().split("-")

    num = vals[0]
    connections = vals[1].split(",")

    #add edges to dict (both ways)
    for connection in connections:
        graph.setdefault(connection, set()).add(num)
        graph.setdefault(num, set()).add(connection)


#make empty grid (the right size)
#assuming it is a square:
try:
    sideLength = int(math.sqrt(len(graph)))
except:
    print("Error: not a square number of nodes; can't be square")
    quit()

grid = [['' for j in range(sideLength)] for i in range(sideLength)] 

#fill in first corner - any value with only two nodes
corners = []
for item in graph:
    if len(graph[item]) == 2:
        corners.append(item)

grid[0][0] = corners[0]

#fill in first 2 items ajdacent to corner
grid[0][1] = list(graph[grid[0][0]])[0]
grid[1][0] = list(graph[grid[0][0]])[1]

#fill in each item based on 2 adjacent!

#iterate until filled in
while any('' in line for line in grid):
    for i in range(sideLength):
        for j in range(sideLength):
            if grid[i][j] == '':
                #corner
                if (i==0 or i == sideLength-1) and (j==0 or j==sideLength-1):
                    #top right
                    if i==sideLength-1 and j==0:
                        adjacent = grid[sideLength-2][0]
                    #bottom left
                    elif i==0 and j==sideLength-1:
                        adjacent = grid[0][sideLength-2]
                    #bottom right
                    elif i==sideLength-1 and j==sideLength-1:
                        if grid[sideLength-2][sideLength-1] != '':
                            adjacent = grid[sideLength-2][sideLength-1]
                        else:
                            adjacent = grid[sideLength-1][sideLength-2]
                        
                        
                    if adjacent != '':
                        #find corner with this adjacent
                        for corner in corners:
                            if adjacent in graph[corner]:
                                grid[i][j] = corner

                                # corners.pop(corners.index(corner))
                                break



                #edge
                elif (i==0 or i == sideLength-1) or (j==0 or j==sideLength-1):
                #edge
                    #find previous value on the edge

                    #on vertical edge
                    if i==0 or i == sideLength-1:
                        adjacentEdge=grid[i][j-1]

                    #on a horizontal edge
                    else:
                        adjacentEdge=grid[i-1][j]

                    if adjacentEdge != '':
                        adjacents = graph[adjacentEdge]

                        #count how many are in grid
                        count = 0
                        for a in adjacents:
                            if any(a in line for line in grid):
                                count += 1

                        #if theres only one not placed... place it!
                        if count == len(adjacents)-1:
                            for a in adjacents:
                                if not any(a in line for line in grid):
                                    grid[i][j] = a


                #in middle of grid(not edge or corner)
                else:
                    #check if 2 adjacent exist (could be anywhere)
                    adjacent1 = grid[i-1][j]
                    adjacent2 = grid[i][j-1]

                    # print(f"Adjacent1: {adjacent1}, Adjacent2: {adjacent2}")

                    if adjacent1 != '' and adjacent2 != '':
                        commonConnections = set(graph[adjacent1]).intersection(set(graph[adjacent2]))
                        # print(f"Common connections: {commonConnections}")
                        for num in commonConnections:
                            if not any(num in line for line in grid):
                                # print(adjacent1, adjacent2, num)
                                grid[i][j] = num
                                break

#find midpoint
midpoint = sideLength//2+1
print(grid[midpoint-1][midpoint-1])


#convert to numeric then matrix
old_grid = np.matrix(np.asarray(grid, dtype=int))
print(old_grid)

## we need
# p1 = (47,30)
# p2 = (29,59)
# p3 = (56,35)

#p1 -> p2: (-18, 29)
#p2 -> p3: (27, -24)

#find the translations between each points for the rotations
for i in range(4):
    old_grid = np.rot90(old_grid)
    print(f"Rotation: {i}*90 degrees")

    print(f"p1->p2: {np.where(old_grid == 2)[0][0] - np.where(old_grid == 1)[0][0], np.where(old_grid == 2)[1][0] - np.where(old_grid == 1)[1][0]}")
    print(f"p2->p3: {np.where(old_grid == 3)[0][0] - np.where(old_grid == 2)[0][0], np.where(old_grid == 3)[1][0] - np.where(old_grid == 2)[1][0]}")
    print()

#so... we want 3 rotations; can leave as is
print(f"p1: {np.where(old_grid == 1)}")

#p1 currently at (27,4); so we translate by (+20,+26). Lets check:
print(f"p1: {np.where(old_grid == 1)[0][0]+20, np.where(old_grid == 1)[1][0]+26}")
print(f"p2: {np.where(old_grid == 2)[0][0]+20, np.where(old_grid == 2)[1][0]+26}")
print(f"p3: {np.where(old_grid == 3)[0][0]+20, np.where(old_grid == 3)[1][0]+26}")

#those are correct; find output
print(f"p2026: {np.where(old_grid == 2026)[0][0]+20, np.where(old_grid == 2026)[1][0]+26}")

