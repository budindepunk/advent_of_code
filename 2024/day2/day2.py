reports = []
with open('input', 'r') as f:
    for line in f:
        reports.append(line.strip().split(' '))

# only increasing or decreasing
# only by 1, 2 or 3
unsafe = []

def check(report):
    sign = 1 if int(report[1]) > int(report[0]) else -1
    for i in range(len(report) - 1):
        diff = (int(report[i + 1]) - int(report[i]))
        if diff * sign < 0: # same sign
            return 0
        elif abs(diff) > 3 or abs(diff) < 1:
            return 0
    return 1

def make_safe(report):
    for j in range(len(report)):
        new_report = report[:j] + report[j + 1:]
        if check(new_report):
            return 1
    return 0

part1 = 0
for report in reports:
    if check(report):
        part1 += 1

part2 = 0
for report in reports:
    if make_safe(report):
        part2 += 1

print('part 1:', part1)
print('part 2:', part2)