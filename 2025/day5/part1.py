def main():
	file = open("input", "r")

	flag = False

	fresh_ranges = []
	ingredients = []

	for line in file:
		if line == "\n":
			flag = True
		elif flag == False:
			fresh_ranges.append(line)
		else:
			ingredients.append(int(line))
	
	count = 0
	for ing in ingredients:
		done = False
		for fresh_range in fresh_ranges:
			bounds = fresh_range.split("-")
			if ing >= int(bounds[0]) and ing <= int(bounds[1]):
				done = True
				count += 1
				break
			if done:
				break
	print(f"fresh count: {count}")


main()