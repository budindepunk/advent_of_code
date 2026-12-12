
def take_path(all_lines, start, path):
	global total
	laser_column = path
	if start == len(all_lines) - 1:
		total += 1
		return
	for row in range(start, len(all_lines)):
		if all_lines[row][laser_column] == '^':
			take_path(all_lines, row + 1, laser_column - 1)
			take_path(all_lines, row + 1, laser_column + 1)
			return
		else:
			take_path(all_lines, row + 1, laser_column)
			return

def main():
	file = open("example", "r")

	global total
	total = 0
	all_lines = []
	for line in file:
		all_lines.append(line)
	
	laser_column = all_lines[0].find('S')
	start = 1
	take_path(all_lines, start, laser_column)
				
	print(total)

main()