def main():
	file = open("input_just_one", "r")

	buttons = []
	for line in file:
		things = line.split(" ")
		lights = things[0]
		for i in range(1, len(things) - 1):
			button = things[i][1:-1]
			button = button.split(",")
			ints = []
			for b in button:
				ints.append(int(b))
			buttons.append(tuple(ints))


	print(f"machine: {lights}")
	bin_str = ""
	for c in range(1, len(lights) - 1):
		if lights[c] == "#":
			bin_str += '1'
		else:
			bin_str += '0'
	print(f"bin_str: {bin_str}")
	lights_bin = int(bin_str, 2)

	# print(f"lights_bin: {lights_bin}")
	# print(f"lights_bin as str: {str(lights_bin)}")

	# print(f"buttons: {buttons}") # tuples with 1 element have a comma anyway


main()