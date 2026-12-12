def main():
	file = open("input", "r")

	all_lines = []
	for row in file:
		all_lines.append(row)

	laser_columns = []
	for i in range(len(all_lines[0])):
		if all_lines[0][i] == 'S':
			laser_columns.append(i)


	# what if instead of list for laser_columns i had a dictionary
	# apparently its faster for looking things up
	# key: what number, value: how many times

	linecount = 0
	for line in all_lines:
		linecount += 1
		print(f"line {linecount}...")
		if "^" not in line:
			continue
		for i in range(len(line)):
			if line[i] == '^' and i in laser_columns:
				c = laser_columns.count(i)
				for j in range(c):
					laser_columns.remove(i)
					laser_columns.append(i - 1)
					laser_columns.append(i + 1)

	print(f"part2: {len(laser_columns)}")


main()