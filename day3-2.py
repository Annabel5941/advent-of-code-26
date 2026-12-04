#get (squared) euclidean distance
def squared_distance_between(p1,p2):
    return (p1[0]-p2[0])**2 + (p1[1]-p2[1])**2

#it is a square if for all distances between 6 points:
# 4 are equal            (the sides)
# 2 are equal and larger (the diagonals)

#inputs 4 coords in format [[x1,y1],[x2,y2],...]
def check_square(points):

    #calculate all (squared) distances
    distances = []
    for i in range(4):
        for j in range(i+1,4):
            distances.append(squared_distance_between(points[i], points[j]))

    distances.sort()

    ##check first 4 are the same
    if (distances[0] != distances[3]):
        return False

    #check 2 are larger, and the same
    if (distances[4] == distances[3] or distances[4] != distances[5]):
        return False

    return True

#get input
with open("day3input.txt", "r") as f:
    lines = f.readlines()

grid = [list(line.strip()) for line in lines]

#grid is in a 2d array; each value stored as grid[row][column]

hashLocations = []

for i in range(len(grid)):
    for j in range(len(grid[i])):
        if grid[i][j] == '#':
            hashLocations.append((i, j))

##keep track or squares so we don't repeat
squares = []

#just try all locations I guess....
for i in range(len(hashLocations)):
    for j in range(i, len(hashLocations)):
        for k in range(j, len(hashLocations)):
            for l in range(k, len(hashLocations)):

                square = [hashLocations[i], hashLocations[j], hashLocations[k], hashLocations[l]]
                if check_square(square):

                    #check square doesn't already exist...
                    sorted_square = sorted(square)
                    if sorted_square not in squares:
                        squares.append(sorted_square)

print("Number of squares found:", len(squares))


