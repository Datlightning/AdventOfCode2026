with open("day1/input.txt") as f:
    lines = f.read().split("\n")

p1 = 0
p2 = 0
counts = {}
highest = [[0,0],[0,0],[0,0]]
lowest = [[0,len(lines)],[0,len(lines)],[0,len(lines)]]
for number in lines:
    n = int(number)
    if n in counts:
        counts[n] += 1
    else:
        counts[n] = 1
ranked = sorted(list(map(int, counts.keys())), key = lambda x : counts[int(x)], reverse = True)
p1 = ranked[:3]
p2 = ranked[-3:]
p1 = p1[0] * p1[1] * p1[2]
p2 = p2[0] * p2[1] * p2[2]

print(p1)
print(p2)