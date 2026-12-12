# matthias suggested: check points are in the polygon as you add them to square_edges.
# if one isnt, dont continue. i havent made this work correctly yet

from operator import itemgetter

def get_square_edges(corners: list, poly_edges: list, poly_edges_set: set):
	square_edges = corners.copy()
	# follow red tile path
	for i in range(len(corners)):
		next = i + 1 if not (i == (len(corners)) - 1) else 0
		# what coord do they share?
		# is the other coord increasing or decreasing?
		if corners[i][0] == corners[next][0]: # ex: (7, 3) (7, 1)
			increase = 1 if (corners[i][1] < corners[next][1]) else -1
			curr = corners[i][1] + increase
			while (curr != corners[next][1]):
				new_point = (corners[i][0], curr)
				if (new_point not in poly_edges_set) and (point_in_polygon(new_point, poly_edges) == False):
					return None
				square_edges.append(new_point)
				curr += increase
			
		elif corners[i][1] == corners[next][1]: # ex: (7, 1) (11, 1)
			increase = 1 if (corners[i][0] < corners[next][0]) else -1
			curr = corners[i][0] + increase
			while(curr != corners[next][0]):
				new_point = (curr, corners[i][1])
				if (new_point not in poly_edges_set) and (point_in_polygon(new_point, poly_edges) == False):
					return None
				square_edges.append(new_point)
				curr += increase

	edges_set = set(square_edges)
	return edges_set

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

	# edges_sort = sorted(edges, key=itemgetter(1, 0))
	#edges_set = set(edges)
	return edges

def point_in_polygon(point, red_tiles: list):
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

def is_square_valid(corner1, corner2, red_tiles, poly_edges, poly_edges_set):
	corner3 = (corner1[0], corner2[1])
	corner4 = (corner2[0], corner1[1])
	corners = [corner1, corner2, corner3, corner4]

	for c in corners: # check corners first. can discard some faster
		if c not in poly_edges:
			if point_in_polygon(c, red_tiles) == False:
				return False 

	square_edges = get_square_edges(corners, poly_edges, poly_edges_set)
	if square_edges == None:
		return False

	for tile in square_edges:
		if tile not in poly_edges: # if its not one of the shape's edges...
			if point_in_polygon(tile, red_tiles) == False: # check it's inside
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
	edges_set = set(edges)

	# what if i sort them so i can start checking squares from the farthest away
	# thus minimizing the amount of times my biggest area will be updated

	# red_tiles = sorted(red_tiles, key=itemgetter(1, 0))

	print("checking squares...")

	biggest = 0
	amt = len(red_tiles)
	for i in range(amt):
		print(f"{i + 1}/{amt}")
		tile1 = red_tiles[i]
		# dont repeat
		for j in range(i + 1, amt):
			tile2 = red_tiles[j]
			if tile1 == tile2:
				continue
			if tile1[0] == tile2[0] or tile1[1] == tile2[1]:
				continue
			# if the area is promising verify the square. otherwise dont bother
			area = ((abs(tile1[0] - tile2[0]) + 1) * (abs(tile1[1] - tile2[1]) + 1))
			if area > biggest:
				# print(f" area {area}")
				if is_square_valid(tile1, tile2, red_tiles, edges, edges_set) == True:
					# print(f"  valid")
					biggest = area
			else:
				continue

	print(f"biggest area!!! = {biggest}")

main()