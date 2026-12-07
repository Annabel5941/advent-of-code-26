import re
from itertools import product

#get buttons
with open("day5input.txt", "r") as f:
    line = f.readline()

buttons = line.split(" ")

#option to press nothing
buttons.append('pass')

#find all combinations of (up to) 3 buttons
combinations = []

for b1 in buttons:
    for b2 in buttons:
        for b3 in buttons:
            if (b1,b2,b3) not in combinations:
                combinations.append((b1,b2,b3))


#find the output for a given set of buttons...
def calculate(buttons, currentDisplay):
    output = []


    for button in buttons:

        oldDisplay = currentDisplay

        value = re.sub(r'\d+','',button)
        # print(f"\tButton: {button}\tParsed: {value}")
        match value:
            #multiply *A
            case '[*]':
                try:
                    num = int(button[2])
                    currentDisplay = str(int(currentDisplay)*num)
                except:
                    continue

            #divide //A
            case '[/]':
                try:
                    num = int(button[2])
                    currentDisplay = str(int(currentDisplay)//num)
                except:
                    continue

            #replace A->B
            case '[->]':
                num1 = button[1]
                num2 = button[4]
                chars = []
                for digit in currentDisplay:
                    if digit == num1:
                        chars.append(num2)
                    else:
                        chars.append(digit)
                currentDisplay = ''.join(chars)

            #oct (replaces with octal digits)
            case '[oct]':
                try:
                    octal = "{0:o}".format(int(currentDisplay))
                    currentDisplay = str(octal)
                except:
                    continue

            #bksp
            case '[bksp]':
                #if 0-1 digits, set to zero
                if len(currentDisplay) <= 1:
                    currentDisplay = '0'
                #if several digits, remove the last
                else:
                    currentDisplay = currentDisplay[:-1]

            #do nothing []
            case 'pass':
                continue

            #else number
            case '[]':
                num = int(button[1])

                if int(currentDisplay) == 0:
                    currentDisplay = str(num)
                else:
                    currentDisplay = str(currentDisplay) + str(num)

        #make sure not over 4 digits
        if len(str(currentDisplay)) > 4:
            currentDisplay = oldDisplay

        # print("\tresult:", currentDisplay)
    return currentDisplay


outputs = set()
for combination in combinations:
    outputs.add(calculate(combination, '0'))


total = 0
for num in outputs:
    total += int(num)


print(total)
