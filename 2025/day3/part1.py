
def main():
	file = open("input", "r")
	joltage = 0
	for line in file:

		highest1 = 0
		checkpoint = 0
		for i in range(len(line) - 2):
			if int(line[i]) > highest1:
				highest1 = int(line[i])
				checkpoint = i + 1

		highest2 = 0
		for j in range(checkpoint, (len(line) - 1)):
			if int(line[j]) > highest2:
				highest2 = int(line[j])

		joltage += highest1 * 10 + highest2

	print(joltage)

main()