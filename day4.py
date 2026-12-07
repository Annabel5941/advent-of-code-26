with open("day4input.txt", "r") as f:
    lines = f.readlines()

#part 1 arrays
# barcodes = [list(line.strip()) for line in lines]

#part 2 array
barcodes = [[char for line in lines for char in line.strip()]]


total_lengths = 0

def valid(barcode, length):
    #create sub arrays consisting of every nth character
    arrays = [barcode[i::length] for i in range(length)]

    #check they only contain 1 character (or ?, ie contains 2 characters, including ?)
    for subarray in arrays:
        #get unique chars
        chars = set(subarray)

        if not (len(chars)==1 or (len(chars)==2 and '?' in chars)):
            return False

    return True


for barcode in barcodes:
    #we will try with length 1 (min possible) and increment until the correct one is found
    for length in range(1,len(barcode)+1):
        if valid(barcode, length):
            total_lengths += length
            break

print(total_lengths)