
i can count how many times each number shows up in my button presses.
(0, 1) x 1 + (0, 2) x 1 => i have 0 two times, 2 and 1 one time each.
what i have an even number of times is off, odd is on.

backtracking for this would get very slow fast.

addition can be done in any order to the same result. the order of button presses doesn't matter: if i look at the buttons in order i don't think i have to look back.

look at machine:
- what lights do i want on? keep them in a set
look at buttons:

can represent them in binary:

101   xor operation ^ flips the bits
001

100

#..#..#

for char in line:
	if char == '#'
		string += "1"
	else:
		string += "0"

target_in_binary = int(string, 2) => base 2