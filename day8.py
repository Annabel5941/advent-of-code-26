import time

with open("day8input.txt", "r") as f:
    lines = f.readlines()

string = lines[0].split(":")[1].strip()
start = int(lines[1].split(":")[1].strip())
length = int(lines[2].split(":")[1].strip())

start += 100000000000000

def construct_to_length(string, length):
    n = 1
    while len(string) < length:
        substr = string[n-1:(n-1)+n]

        #add in reverse
        for i in range(len(substr)-1, -1, -1):
            string += substr[i]

        n+=1

        print(f"\r{round(len(string)/length, 5)}% of characters found", end="", flush=True)

    return string

output = construct_to_length(string, start+length)

print(output[start-1:start+length-1])



