def do_operation(current):
	# extract operation
	operation = current[0][-1]
	first_copy = current[0][:-1]
	current.pop(0)
	current.append(first_copy)

	# do it
	result = 0 if operation == '+' else 1
	for num in current:
		if operation ==  '+':
			result += int(num)
		elif operation == '*':
			result *= int(num)
	return result

def main():
	file = open("input", "r")

	all_lines = []
	for line in file:
		all_lines.append(line)
	length = len(line)

	total = 0
	current = []
	print(length)
	# construct new string column by column
	# do operation when finding separation column
	for col in range(length):
		test = ""
		for line in all_lines:
			test += line[col]
		if col == length - 1:
			current.append(test)
			total += do_operation(current)
			current = []
		elif test.isspace():
			total += do_operation(current)
			current = []
		else:
			current.append(test)
			
	print(total)

main()