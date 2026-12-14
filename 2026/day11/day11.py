instructions = []

with open('day11_input', 'r') as f:
    for line in f:
        instructions.append(line.strip().split(' '))

acc = 2026
def part1(acc, instructions):
    for step in instructions:
        if len(step) == 9:
            # there is condition
            if step[-2] == '<':
                if acc >= int(step[-1]):
                    continue
            if step[-2] == '>':
                if acc <= int(step[-1]):
                    continue
        # apply rule
        if step[3] == '+':
            acc += int(step[4])
        if step[3] == '-':
            acc = int(step[2]) - acc
    return acc

print('part 1:', part1(acc, instructions))

# part 2
# process rules - bottom to top
def part2(reversed_instructions, options):
    for i, step in enumerate(reversed_instructions):
        new_ops = set()
        # print(i, len(options), step) # to know where we are
        for start, end in options:
            # apply rule
            if step[3] == '+':
                new_start = start - int(step[4])
                new_end = end - int(step[4])
            if step[3] == '-':
                new_start = int(step[2]) - end + 1
                new_end = int(step[2]) - start + 1
            #print('    ', acc, new)
            if len(step) == 9:
                a = int(step[-1])
                if step[-2] == '<':
                    new_ops.add((new_start, min(new_end, a)))
                    new_ops.add((max(a, start), end))
                if step[-2] == '>':
                    new_ops.add((max(a + 1, new_start), new_end))
                    new_ops.add((start, min(end, a + 1)))
            else:
                new_ops.add((new_start, new_end))
        new_ops = {(a, b) for a, b in new_ops if b > a}
        new_ops = new_merge(list(sorted(new_ops))) # i can do it always. doesnt matter
        options = new_ops
    return options # intervals, not merged

def compare(i, j):
    # sorted by first coord
    if i == j:
        return 1 # the same exactly -> keep just one
    if i[0] == j[0]:
        if i[1] > j[1]: # i contains j -> keep i
            return 1
        if i[1] < j[1]: # j contains i -> keep j
            return 2
    if i[0] < j[0]:
        if i[1] > j[1]: # i contains j -> keep i
            return 1
        if i[1] >= j[0]: # fuse them -> i[0], j[1]
            return 3
        if i[1] < j[0]: # no overlap -> keep both
            return 0
    # j[0] will never be > i[0] if they are sorted

def new_merge(intervals):
    curr = 0
    while True:
        i = curr
        if (i + 1 > len(intervals) - 1):
            break
        # compare each with the next one
        c = compare(intervals[i], intervals[i+1])
        if not c:
            # they both stay. move on.
            curr += 1
        elif c == 1:
            # skip the next one (j), it was eaten.
            intervals = intervals[:i + 1] + intervals[i + 2:]
        elif c == 2:
            # j contains i and i is discarded
            intervals = intervals[:i] + intervals[i + 1:]
        elif c == 3:
            # they are fused
            intervals[i] = (intervals[i][0], intervals[i + 1][1])
            intervals = intervals[:i + 1] + intervals[i + 2:]

    return intervals

reversed_instructions = list(reversed(instructions))
options = set()
options.add((2026, 2027))
result = part2(reversed_instructions, options)
print('part 2:', sum(bb - aa for aa, bb in result))