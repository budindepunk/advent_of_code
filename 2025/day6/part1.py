def main():
	file = open("input", "r")

	all_lines = []
	for line in file:
		line = line.split(" ")
		# remove spaces
		for element in line[:]:
			if element == '' or element == '\n':
				line.remove(element)
			# trim annoying new line char
			elif element[-1] == '\n':
				copy = element[:-1]
				line.remove(element)
				line.append(copy)
		all_lines.append(line)
	
	total = 0
	for column in range(len(all_lines[0])):
		test = []
		# construct numbers
		for curr_line in all_lines:
			test.append(curr_line[column])
		# determine operation
		operation = test.pop()
		result = 0 if operation == '+' else 1
		# do it
		for num in test:
			if operation ==  '+':
				result += int(num)
			elif operation == '*':
				result *= int(num)
		total += result

	print(total)

main()