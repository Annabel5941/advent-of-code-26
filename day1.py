arr = []

with open("input.txt", "r") as f:
    for line in f:
        arr.append(int(line.strip()))

#dict with numbers and counts
dict = {}

for num in arr:
    if num in dict.keys():
        dict[num] += 1
    else:
        dict[num] = 1


#sort by most common
sorterKeys = sorted(dict.keys(), key=lambda key: dict[key], reverse=False)

#print product of first 3
print(sorterKeys[0] * sorterKeys[1] * sorterKeys[2])