
def do_grid(grid):
	cols = len(grid[0]) - 1 # dont count \n at the end
	rows = len(grid)

	new_grid = []

	# for line in grid:
	# 	print(line)

	total = 0
	for x in range(cols):
		line = ""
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
							neighbors += 1
				#print(f"total roll neighbors: {neighbors}\n\n")
				if neighbors < 4:
					total += 1
					line = line + "."
				else:
					line = line + "@"
			else:
				line = line + "."
		line = line + "\n"
		new_grid.append(line)
	
	print(f"removed {total} rolls\n\n")
	if total != 0:
		total += do_grid(new_grid)
	return total

def main():
	file = open("input", "r")
	grid = []

	for line in file:
		grid.append(line)


	# recurse until total is 0 -- no rolls accessible
	# add up the totals
	total = do_grid(grid)

	
	print(f"total removed rolls = {total}")

main()