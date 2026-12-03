lines = []
with open('day2/input.txt') as file:
    lines = list(file.read())

idx = 0
string = "roygbv"
string2 = string
value = 6
l = len(string)
lookup = {
}
bestmove = {

}
options = set(lines)
for s in string:
    lookup[s] = {}
    bestmove[s] = {}
    valid_keys = []
    for s2 in string2:
        lookup[s][s2] = value
        value %= 6
        value += 1
        if s2 in options:
            valid_keys.append(s2)
    bestmove[s] = sorted(valid_keys, key = lambda x : lookup[s][x], reverse= True)
    value = 6
    string2 = string2[1:] + string2[0]

lines2 = []
position = "r"
while options:
    options.remove(position)
    lines2.extend([position for _ in range(lines.count(position))])
    idx = 0
    new_move = position
    while options and new_move not in options:
        new_move = bestmove[position][idx]
        idx += 1
    position = new_move
    # print(lines2)
    

p1 = 0
position = "r"
for i in lines:
    p1 += lookup[position][i]
    position = i
print(f"Part 1 {p1}")

p2 = 0
position = "r"
for i in lines2:
    p2 += lookup[position][i]
    position = i

    
print(f"Part 2: {p2}")