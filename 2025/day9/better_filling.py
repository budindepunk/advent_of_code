# red tiles can be a list, for fast iteration
# a separate set should contain all red and green tiles, for fast lookup when verifying square
from operator import itemgetter

def get_edges(red_tiles: list):
	edges = red_tiles.copy()
	# follow red tile path
	for i in range(len(red_tiles)):
		next = i + 1 if not (i == (len(red_tiles)) - 1) else 0
		# what coord do they share?
		# is the other coord increasing or decreasing?
		if red_tiles[i][0] == red_tiles[next][0]: # ex: (7, 3) (7, 1)
			increase = 1 if (red_tiles[i][1] < red_tiles[next][1]) else -1
			curr = red_tiles[i][1] + increase
			while (curr != red_tiles[next][1]):
				edges.append(tuple([red_tiles[i][0], curr]))
				curr += increase
			
		elif red_tiles[i][1] == red_tiles[next][1]: # ex: (7, 1) (11, 1)
			increase = 1 if (red_tiles[i][0] < red_tiles[next][0]) else -1
			curr = red_tiles[i][0] + increase
			while(curr != red_tiles[next][0]):
				edges.append(tuple([curr, red_tiles[i][1]]))
				curr += increase

	edges = sorted(edges, key=itemgetter(1, 0))
	return edges

def get_inside(edges: list):
	inside_loop = []
	just_painted = False
	for i in range(len(edges)):
		# if there is no next one
		if i + 1 == len(edges):
			break
		elif just_painted == True:
			just_painted = False
			continue
		# if next edge tile is adjacent, skip i++
		elif edges[i][0] + 1 == edges[i + 1][0]:
			continue
		# if next edge tile is in a different row, skip i++
		elif edges[i][1] != edges[i + 1][1]:
			continue
		# if next edge tile is in same row, diff columns > 1: "color" in between. i = i + 2
		elif (edges[i][1] == edges[i + 1][1]) and (edges[i + 1][0] - edges[i][0]) > 1:
			j = 1
			while j < (edges[i + 1][0] - edges[i][0]):
				inside_loop.append(tuple([edges[i][0] + j, edges[i][1]]))
				j += 1
			if edges[i + 1][1] == edges[i][1]:
				just_painted = True
	return inside_loop

def is_square_valid(corner1, corner2, valid_tiles):
	# i can probably check less here. only the edges for sure. only the corners i think not
	square_height = abs(corner2[1] - corner1[1])
	square_width = abs(corner2[0] - corner1[0])

	area_tiles = []
	increase_j = 1 if corner1[0] < corner2[0] else -1
	increase_i = 1 if corner1[1] < corner2[1] else -1
	for i in range(square_height + 1):
		for j in range(square_width + 1):
			area_tiles.append(tuple([corner1[0] + (increase_j * j), corner1[1] + (i * increase_i)]))

	for tile in area_tiles:
		if tile not in valid_tiles:
			return False
	return True

def main():
	file = open("example", "r")

	red_tiles = []
	width = 0
	height = 0
	for line in file:
		coords = line.split(",")
		coords[0] = int(coords[0])
		coords[1] = int(coords[1])
		if coords[0] > width:
			width = coords[0] + 1
		if coords[1] > height:
			height = coords[1] + 1
		red_tiles.append(tuple(coords))
	
	print(f"input read. height = {height}, width = {width}")

	# all red + green tiles
	edges = get_edges(red_tiles)

	# add everything inside the loop?
	inside = set(get_inside(edges))

	# single set for everything valid
	valid_tiles = set(edges).union(inside)

	biggest = 0
	for tile1 in red_tiles:
		for tile2 in red_tiles:
			if tile1 == tile2:
				continue
			if tile1[0] in tile2 or tile1[1] in tile2:
				continue
			# if the area is promising verify the square. otherwise dont bother
			area = ((abs(tile1[0] - tile2[0]) + 1) * (abs(tile1[1] - tile2[1]) + 1))
			if area > biggest:
				if is_square_valid(tile1, tile2, valid_tiles) == True:
					biggest = area
			else:
				continue

	print(f"biggest area!!! = {biggest}")

	#is_square_valid((11, 7), (2, 3), valid_tiles)

	# draw grid to check
	# for x in range(9):
	# 	line = ""
	# 	for y in range(14):
	# 		if tuple([y, x]) in valid_tiles:
	# 			line += "X"
	# 		else:
	# 			line += "."
	# 	print(line)

main()