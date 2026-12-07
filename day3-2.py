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

##keep track or squares; set to prevent duplicates
squares = set()

#just try all locations I guess....
for i in range(len(hashLocations)):
    for j in range(i+1, len(hashLocations)):

        #calculate where the other two need to be...
        p1 = hashLocations[i]
        p2 = hashLocations[j]

        #get vector p1 -> p2 and rotate by 90 degrees to find p3

        #p1: (0,1)
        #p2: (1,4)

        #delta x: 1
        #delta y: 3

        #p3: (3,0) = (p1[x]+delta y, p1[y]-delta[x])
        delta = (p2[0]-p1[0], p2[1]-p1[1])

        p3 = (p1[0]+ delta[1], p1[1]- delta[0])
        #and add same vector to get p4
        p4 = (p3[0]+delta[0], p3[1]+delta[1])


        if p3 in hashLocations and p4 in hashLocations:
            squares.add(tuple(sorted([p1,p2,p3,p4])))

print("Number of squares found:", len(squares))


