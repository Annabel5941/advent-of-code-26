with open("day3input.txt", "r") as f:
    lines = f.readlines()

grid = [list(line.strip()) for line in lines]

#grid is in a 2d array; each value stored as grid[row][column]

hashLocations = []

for i in range(len(grid)):
    for j in range(len(grid[i])):
        if grid[i][j] == '#':
            hashLocations.append((i, j))

#go through each position in turn; we need all possible pairs where one has the same row, and one is the same column
#we then need a third that shares their other 2 coords

##keep track or squares so we don't repeat
squares = []

for position in hashLocations:
    row, col = position
    # Find all positions in the same row
    same_row = [pos for pos in hashLocations if pos[0] == row and pos != position]
    # Find all positions in the same column
    same_col = [pos for pos in hashLocations if pos[1] == col and pos != position]

    # Check for third positions that can form a rectangle
    for r_pos in same_row:
        for c_pos in same_col:
            #check if the fourth corner exists
            potential_corner = (c_pos[0], r_pos[1])
            if potential_corner in hashLocations:
                #check its a square not a rectangle!
                if abs(r_pos[1] - col) == abs(c_pos[0] - row):
                    #check square doesn't already exist...
                    sorted_square = sorted([position, r_pos, c_pos, potential_corner])
                    if sorted_square not in squares:
                        squares.append(sorted_square)

print("Number of squares found:", len(squares))