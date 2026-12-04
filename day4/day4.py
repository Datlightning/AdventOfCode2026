lines = []
with open("day4/input.txt") as file:
    lines = file.read().split("\n")

def minimum_output(line):
    l = len(line)
    for p in range(l):
        valid = True
        for i in range(p + 1):
            group = set(line[i::(p + 1)])
            if "?" in group:
                group.remove("?")
            if not (len(group) == 1 or len(group) == 0):
                valid = False
        if valid:
            return  p+ 1
                


    return 0
p1 = 0
# minimum_output(lines[0])
# exit()
for line in lines:
    p1 += minimum_output(line)
p2 = minimum_output(''.join(lines))
print(f"Part 1: {p1}")
print(f"Part 2: {p2}")