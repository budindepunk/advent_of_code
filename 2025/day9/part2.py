# https://en.wikipedia.org/wiki/Point_in_polygon
# my shape is a simple polygon: https://en.wikipedia.org/wiki/Simple_polygon
# takes a few minutes. be patient

from operator import itemgetter

def get_edges(red_tiles: list):
	edges = red_tiles.copy()
	# follow red tile path
	for i in range(len(red_tiles)):
		next = (i + 1) % len(red_tiles)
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

	edges_set = set(edges)
	return edges_set

def point_in_polygon(point, red_tiles):
    num_vertices = len(red_tiles)
    x, y = point[1], point[0]
    inside = False

    p1 = red_tiles[0]
    for i in range(1, num_vertices + 1):
        p2 = red_tiles[i % num_vertices]

        if y > min(p1[0], p2[0]):
            if y <= max(p1[0], p2[0]):
                if x <= max(p1[1], p2[1]):
                    x_intersection = (y - p1[0]) * (p2[1] - p1[1]) / (p2[0] - p1[0]) + p1[1]
                    if p1[1] == p2[1] or x <= x_intersection:
                        inside = not inside
        p1 = p2
    return inside

def is_square_valid(corner1, corner2, red_tiles, poly_edges: set):
	corner3 = (corner1[0], corner2[1])
	corner4 = (corner2[0], corner1[1])
	corners = [corner1, corner3, corner2, corner4] # this order is important

	for c in corners: # check corners first. can discard some faster
		if c not in poly_edges:
			if point_in_polygon(c, red_tiles) == False:
				return False 

	square_edges = get_edges(corners)

	for tile in square_edges:
		if tile not in poly_edges: # if its not one of the shape's edges...
			if point_in_polygon(tile, red_tiles) == False: # check it's inside
				return False

	return True

def main():
	file = open("input", "r")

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

	# all red + green tiles
	edges = set(get_edges(red_tiles))

	biggest = 0
	amt = len(red_tiles)
	for i in range(amt):
		tile1 = red_tiles[i]
		for j in range(amt - i):
			tile2 = red_tiles[amt - j -1]
			if tile1 == tile2:
				continue
			if tile1[0] == tile2[0] or tile1[1] == tile2[1]:
				continue
			area = ((abs(tile1[0] - tile2[0]) + 1) * (abs(tile1[1] - tile2[1]) + 1))
			if area > biggest:
				if is_square_valid(tile1, tile2, red_tiles, edges) == True:
					biggest = area

	print(f"biggest area!!! = {biggest}")

main()