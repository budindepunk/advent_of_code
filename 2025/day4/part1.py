def main():
	file = open("input", "r")
	grid = []

	for line in file:
		grid.append(line)
	
	cols = len(grid[0]) - 1 # dont count \n at the end
	rows = len(grid)

	total = 0
	for x in range(cols):
		for y in range(rows):
			if grid[x][y] == '@':
				#print(f"checking roll at [{x}][{y}]")
				neighbors = 0
				for delta_x in range(-1, 2):
					for delta_y in range(-1, 2):
						if y + delta_y >= rows or x + delta_x >= cols:
							continue
						if y + delta_y < 0 or x + delta_x < 0:
							continue
						if delta_x == 0 and delta_y == 0:
							continue
						#print(f"\tneighbor at: [{x + delta_x}][{y + delta_y}]")
						if grid[x + delta_x][y + delta_y] == '@':
							#print("\t\tis roll!")
							neighbors += 1
				#print(f"total roll neighbors: {neighbors}\n\n")
				if neighbors < 4:
					total += 1

	
	print(f"total accessible rolls = {total}")

main()