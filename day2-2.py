#get directions as a character array
with open("day2input.txt", "r") as f:
    line = f.readline().strip()


# line = "roygbvroygbvroygbv"
arr = list(line)


#start by moving all of the initial colour to the start
#then, iteratively, move all of the PREVIOUS colour to the start
##so... we can count how many of each colour there are, and order in teh desired order


#count how many of each colour there are
waypoints = ['r', 'o', 'y', 'g', 'b', 'v']
color_count = {color: 0 for color in waypoints}

for color in arr:
    if color in color_count:
        color_count[color] += 1


#determine order of colors in the output
#we always start at r!
output_order = ['r']  # Start with the first color in the input
#output_order = [arr[0]] # Start with the first color in the input

for i in range(len(waypoints)-1):
    current_index = waypoints.index(output_order[-1])
    next_index = (current_index - 1) % len(waypoints)
    output_order.append(waypoints[next_index])

#create output
output = ''
for colour in output_order:
    output += colour * color_count[colour]

print(output)