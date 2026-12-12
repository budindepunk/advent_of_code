def main():
	file = open("example", "r")

	red_tiles = []
	for line in file:
		coords = line.split(",")
		red_tiles.append(tuple([int(coords[0]), int(coords[1])]))

	biggest = 0
	for tile1 in red_tiles:
		for tile2 in red_tiles:
			if tile1 == tile2:
				continue
			if tile1[0] == tile2[0] or tile1[1] == tile2[1]:
				continue
			area = ((abs(tile1[0] - tile2[0]) + 1) * (abs(tile1[1] - tile2[1]) + 1))
			if area > biggest:
				biggest = area
	print(biggest)

main()