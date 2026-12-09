import json

with open("day7input.txt", "r") as f:
    lines = f.readlines()

#parse each line

def add_entry(dict, key, entry_dict, coords=None):
    bucket = dict.setdefault(key, {
        "coords": coords,
        "entries": [],
    })
    if coords is not None:
        bucket["coords"] = coords
    bucket["entries"].append(entry_dict)

dict = {}

for line in lines:
    vals = line.strip().split(" ")

    letter = vals[0]
    description = vals[2]

    match description:
        case 'at':
            dict.setdefault(letter, {"coords": None, "entries": []})["coords"] = vals[3].split(",")

        case 'between':
            # {letter} is between A and B

            lettersBetween = [vals[3], vals[5]]

            add_entry(dict=dict, key=letter, entry_dict={
                "description": "between",
                "lettersBetween": lettersBetween
            })

            #add the reverse, if it isn't already there with something better
            #this is in the format
            #{letter} is between A and B

            add_entry(dict=dict, key=lettersBetween[0], entry_dict={
                "description": "between others",
                "letter": letter,
                "A": lettersBetween[1]
            })

            add_entry(dict=dict, key=lettersBetween[1], entry_dict={
                "description": "between others",
                "letter": letter,
                "A": lettersBetween[0]
            })

        #otherwise, from
        case _:
            letterFrom = vals[4]
            coordsFrom = vals[2].split(",")

            add_entry(dict=dict, key=letter, entry_dict={
                "description": "from",
                "letterFrom": letterFrom,
                "coordsFrom": [int(coordsFrom[0]), int(coordsFrom[1])]
            })

            add_entry(dict=dict, key=letterFrom, entry_dict={
                "description": "from",
                "letterFrom": letter,
                "coordsFrom": [-int(coordsFrom[0]), -int(coordsFrom[1])]
            })


def get_coords(letter):
    try:
        data = dict[letter]

    except:
        print(f"Error, can't find letter {letter} in dictionary")
        return None


    #will be the case is already found, or if "at"
    if data["coords"] is not None:
        return data["coords"]

    else:

        for entry in data["entries"]:

            try:

                if entry["description"] == "from":
                    #calculate coords from the next letter
                    letterFromCoords = get_coords(entry["letterFrom"])

                    if letterFromCoords == None:
                        return [0,0]

                    coordsFromLetter = entry["coordsFrom"]

                    coords = [ int(letterFromCoords[0]) + int(coordsFromLetter[0]) ,  int(letterFromCoords[1]) + int(coordsFromLetter[1]) ]

                    dict[letter]["coords"] = coords
                    return coords

                elif entry["description"] == "between":
                    l1coords = get_coords(entry["lettersBetween"][0])
                    l2coords = get_coords(entry["lettersBetween"][1])

                    if l1coords == None or l2coords == None:
                        break

                    coords = [ (int(l1coords[0]) + int(l2coords[0]))/2 , (int(l1coords[1]) + int(l2coords[1]))/2 ]
                    dict[letter]["coords"] = coords

                    return coords

                elif entry["description"] == "between others":
                    #ie, L is between A and B, but we have the value B (or arbitarily A)
                    A = get_coords(entry["A"])
                    L = get_coords(entry["letter"])

                    if A == None or L == None:
                        return [0,0]

                    #so, B = A + 2* A->L
                    AL = (int(L[0])-int(A[0]), int(L[1])-int(A[1]))

                    coords = [ int(A[0]) + 2*AL[0] , int(A[1]) + 2*AL[1]]

                    dict[letter]["coords"] = coords

                    return coords
            except:
                continue

    print(f"Can't find letter coordinates for {letter}")
    return [0,0]

        

#WGD is between X and TDWW
letters = ["SHOVEL", "X"]
for letter in letters:
    print(f"Found {letter} at: {get_coords(letter)}")


with open("output.json", "w") as f:
    f.write(json.dumps(dict, indent=2))
