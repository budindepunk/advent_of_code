def main():
	file = open("input", "r")

	flag = False

	fresh_ranges = []
	ingredients = []

	for line in file:
		if line == "\n":
			flag = True
		elif flag == False:
			bounds = line.split("-")
			fresh_ranges.append([int(bounds[0]), int(bounds[1])])
		else:
			ingredients.append(int(line))
	
	# sort ranges 
	fresh_ranges.sort()

	total = 0
	prev_highest = 0
	for fr in fresh_ranges:
		if fr[0] <= prev_highest:
			if fr[1] > prev_highest:
				total += fr[1] - prev_highest
				print(f"for range {fr} added {fr[1] - prev_highest} elements")
			else:
				print(f"for range {fr} added nothing")
		else:
			total += fr[1] - fr[0] + 1
			print(f"for range {fr} added {fr[1] - fr[0] + 1} elements")
		if fr[1] > prev_highest:
			prev_highest = fr[1]

	print(f"total: {total}")



main()