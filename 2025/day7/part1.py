def main():
	file = open("example", "r")

	laser_columns = []
	total = 0
	for line in file:
		for i in range(len(line)):
			if line[i] == 'S': #first line
				laser_columns.append(i)
			elif line[i] == '^' and i in laser_columns:
				if (i - 1) not in laser_columns:
					laser_columns.append(i - 1)
				if (i + 1) not in laser_columns:
					laser_columns.append(i + 1)
				laser_columns.remove(i)
				total += 1
	print(total)

main()