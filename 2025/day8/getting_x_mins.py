# this version took too long because of the way i was looking for the shortest x distances

import math

class Vector:
	def __init__(self, x, y, z):
		self.x = x
		self.y = y
		self.z = z
	def __str__(self):
		return "[%s, %s, %s]" % (self.x, self.y, self.z)

def distance(a: Vector, b: Vector):
	dist = (b.x - a.x) * (b.x - a.x)
	dist += (b.y - a.y) * (b.y - a.y)
	dist += (b.z - a.z) * (b.z - a.z) 
	return math.sqrt(dist)

def main():
	file = open("example", "r")
	connections = 10 # 1000 for the real input

	# vector_list[index] = vector
	vector_list = []
	for line in file:
		line = line[:-1]
		split = line.split(",")
		vec = Vector(int(split[0]), int(split[1]), int(split[2]))
		vector_list.append(vec)

	# dict[(i, j)]: distance
	# (i, j) = tuple with two indexes (vector ids)
	distances_dict = {}
	for i in range(len(vector_list)):
		for j in range(len(vector_list)):
			if i == j:
				continue
			# sort them to have no repeats
			lpair = [i, j]
			lpair.sort()
			pair = tuple(lpair)
			if not pair in distances_dict:
				distances_dict[pair] = abs(distance(vector_list[i], vector_list[j]))

	# this part needs to be made more efficient for the real input
	# like this it takes it a couple minutes to get the smallest 1000
	# (but it gets there!)
	smallest_tuples = []
	for i in range(connections):
		mini = min(distances_dict, key=distances_dict.get)
		smallest_tuples.append(mini)
		distances_dict.pop(mini)

	# each circuit is a set. keep them in a list
	circuit_list = []
	for pair in smallest_tuples:
		lgth = len(circuit_list)
		if lgth == 0:
			circuit_list.append(set([pair[0], pair[1]]))
			continue
		# are they already in a set? which?
		i_set = -1 # i is index0
		j_set = -1 # j is index1
		for s in range(lgth):
			if pair[0] in circuit_list[s]:
				i_set = s
			if pair[1] in circuit_list[s]:
				j_set = s

		# if neither in set
		if i_set < 0 and j_set < 0:
			circuit_list.append(set([pair[0], pair[1]]))
		# if i and j in same set
		elif i_set == j_set:
			continue
		# if i in set and j not in set
		elif i_set >= 0 and j_set < 0:
			circuit_list[i_set].add(pair[1])
		# if j in set and i not in set
		elif j_set >= 0 and i_set < 0:
			circuit_list[j_set].add(pair[0])
		# if i and j in different sets
		elif i_set != j_set:
			circuit_list[i_set].update(circuit_list[j_set])
			circuit_list.remove(circuit_list[j_set])

	# get length of 3 biggest circuits
	out = sorted(circuit_list, key=lambda item: len(item), reverse=True)
	length = len(out[0]) * len(out[1]) * len(out[2])
	print(length)

main()