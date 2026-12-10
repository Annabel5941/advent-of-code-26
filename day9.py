from collections import Counter
import json

with open("day9input.txt", "r") as f:
    lines = f.readlines()

grid = []

for line in lines:
    grid.append(list(line.strip()))


def get_connections(point):
    rowNum = point[0]
    colNum = point[1]

    connections = {
        "left": None,
        "right": None,
        "up": None,
        "down": None
    }
    
    #check left
    if colNum > 0:
        val = grid[rowNum][colNum-1]

        # print("Left:", val)

        if val == ".":
            connections["left"] = "free"

        elif val in ["#", "|", "7", "J"]:
            connections["left"] = "blocked"

        else:
            connections["left"] = "connected"
    else:
        connections["left"] = "blocked"

    #check right
    if colNum+1 < len(grid[0]):
        val = grid[rowNum][colNum+1]

        # print("Right:", val)

        if val == ".":
            connections["right"] = "free"

        elif val in ["#", "|", "F", "L"]:
            connections["right"] = "blocked"

        else:
            connections["right"] = "connected"
    else:
        connections["right"] = "blocked"

    #check up
    if rowNum > 0:
        val = grid[rowNum-1][colNum]

        # print("Up:", val)

        if val == ".":
            connections["up"] = "free"

        elif val in ["#", "-", "L", "J"]:
            connections["up"] = "blocked"

        else:
            connections["up"] = "connected"
    else:
        connections["up"] = "blocked"

    #check down
    if rowNum+1 < len(grid):
        val = grid[rowNum+1][colNum]

        # print("Down:", val)

        if val == ".":
            connections["down"] = "free"

        elif val in ["#", "-", "F", "7"]:
            connections["down"] = "blocked"

        else:
            connections["down"] = "connected"
    else:
        connections["down"] = "blocked"


    # print(json.dumps(connections, indent=2))

    return connections


def get_character(connections):
    if connections == []:
        return "."
    
    #work out which character...
    if "left" in connected and "up" in connected:
        char = "J"
    elif "left" in connected and "right" in connected:
        char = "-"
    elif "left" in connected and "down" in connected:
        char = "7"

    elif "up" in connected and "right" in connected:
        char = "L"
    elif "up" in connected and "down" in connected:
        char = "|"

    elif "right" in connected and "down" in connected:
        char = "F"

    return char

#repeat until no changes made
changeMade = True
while changeMade:
    changeMade = False

    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] != '.':
                continue

            connections = get_connections([i,j])

            connected = []

            #we can place if:

            counter = Counter(connections.values())

            # print(counter)

            #2 are blocked (other two either free or connection)
            if counter["blocked"] == 2:
                changeMade = True
                #find the locations which are NOT blocked
                # print("2 blocked")
                for key in connections.keys():
                    if connections[key] != "blocked":
                        connected.append(key)


            #2 are connected
            if counter["connected"] == 2:
                changeMade = True
                # print("2 connected")
                for key in connections.keys():
                    if connections[key] == "connected":
                        connected.append(key)

            char = get_character(connected)
            grid[i][j] = char

            # print(i,j,connected, char)


for row in grid:
    print(''.join(row))
print()


#calculate time to print
print_time = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
    ".": 0,
    "#": 0
}

def time_for_position(position):
    char = grid[position[0]][position[1]]

    time = int(print_time[char])

    #increases by 1 for each ROW
    multiplying_factor = 1 + position[0] + 1000*position[1]

    return time * multiplying_factor

def time_to_print_grid(grid):
    total_time = 0

    for i in range(len(grid)):
        for j in range(len(grid[i])):
            total_time += time_for_position([i,j])

    return total_time

print(time_to_print_grid(grid))
    