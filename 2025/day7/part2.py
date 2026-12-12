# recursive way worked for example but very slow for input (in recursive.py)
# splitting and counting lasers is the way to go:
# in split_laser.py i did it with a list of all "active lasers", very slow to search things in it
# googling i found dictionaries are very fast for lookup, so i adapted test.py to use a dictionary.
# worked :)
# dictionary cheatsheet: https://labex.io/pythoncheatsheet/cheatsheet/dictionaries

def main():
	file = open("input", "r")

	all_lines = []
	for row in file:
		all_lines.append(row)

	# create dictionary: {index: amount_of_lasers_in_it}
	laser_columns = {}
	laser_columns[all_lines[0].index('S')] = 1

	for line in all_lines:
		if "^" not in line:
			continue
		for i in range(len(line)):
			if line[i] == '^' and i in laser_columns:
				# remove i from laser_columns
				amount = laser_columns[i]
				laser_columns.pop(i)
				# add 1 to the value of i-1 and i+1 in laser_columns
				if not i - 1 in laser_columns:
					laser_columns[i - 1] = 0
				laser_columns[i - 1] += amount
				if not i + 1 in laser_columns:
					laser_columns[i + 1] = 0
				laser_columns[i + 1] += amount

	total = 0
	for value in laser_columns.values():
		total += value
	print(f"total possible paths: {total}")


main()