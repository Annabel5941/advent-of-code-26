import re
from itertools import product

#creating a tree to store outputs
#value: the output display at this point
#children: the key refers to the button pressed to get to that child; child is stored as a Node in the dict
class Node:
    def __init__(self, value):
        self.value = value
        self.children = {}

    def add_child(self, key, value):
        self.children.update({key: Node(value)})

    def get_children(self):
        return self.children

    def get_child(self, key):
        return self.children[key]

    def get_value(self):
        return self.value


class Tree:
    def __init__(self):
        self.root = None

    def return_all_values(self):
        values = []

        queue = [self.root]

        while len(queue)>0:
            node = queue[0]
            
            values.append(node.get_value())

            for val in node.get_children().values():
                queue.append(val)

            queue.pop(0)

        return values




#get buttons
with open("day5input.txt", "r") as f:
    line = f.readline()

buttons = line.split(" ")

#option to press nothing
# buttons.append('pass')


def output_from_button(button, currentDisplay):
    oldDisplay = currentDisplay
    
    value = re.sub(r'\d+','',button)

    match value:
        #multiply *A
        case '[*]':
            try:
                num = int(button[2])
                currentDisplay = str(int(currentDisplay)*num)
            except:
                return oldDisplay

        #divide //A
        case '[/]':
            try:
                num = int(button[2])
                currentDisplay = str(int(currentDisplay)//num)
            except:
                return oldDisplay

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
                return oldDisplay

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
            return oldDisplay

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

    return currentDisplay

    
#find the output for a given set of buttons...
def calculate(buttons, currentDisplay):
    for button in buttons:
        currentDisplay = output_from_button(button, currentDisplay)
        
    return currentDisplay


outputTree = Tree()

outputTree.root = Node(value='0')


#calculate possible values
queue = []
queue.append(outputTree.root)

while len(queue)>0:
    node = queue[0]
    # print("Node value:",node.get_value())

    for button in buttons:
        output = output_from_button(button, node.get_value())

        # print(f"Previous display: {node.get_value()}\nButton Pressed: {button}\nOutput: {output}")

        #new value; queue child
        if output != node.get_value():

            #check not already in the tree
            if output not in outputTree.return_all_values():
                node.add_child(key=button, value=output)
                queue.append(node.get_child(button))

    queue.pop(0)


#search tree and output all possible values
outputs = set(outputTree.return_all_values())

total = 0
for value in outputs:
    total += int(value)

print(total)

