import re

superline = ''
all_muls = []
with open('day3_input', 'r') as f:
    for line in f:
        superline += line.strip('\n')

pattern = r'mul\(([0-9]{1,3}),([0-9]{1,3})\)'

sum = 0
all_muls += re.findall(pattern, superline)
for mul in all_muls:
    sum += int(mul[0]) * int(mul[1])

print('part 1:', sum)

# find do()s

a = re.finditer(r'do\(\)', superline)
dos = [(m.start(0), m.end(0)) for m in a]
b = re.finditer(r'don\'t\(\)', superline)
donts = [(m.start(0), m.end(0)) for m in b]

dos = dos + [(0, 0)]

instructions = list(sorted(dos + donts))

sum2 = 0
for i in range(len(instructions)):
    if instructions[i] in dos:
        start = instructions[i][1]
        if i + 1 == len(instructions):
            end = len(superline) - 1
        else:
            end = instructions[i + 1][0]
        section = superline[start:end]
        muls = re.findall(pattern, section)
        for mul in muls:
            sum2 += int(mul[0]) * int(mul[1])

print('part 2:', sum2)