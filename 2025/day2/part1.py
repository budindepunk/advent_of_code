import math

def check_num(x: int):
	x_str = str(x)
	length = len(x_str)
	if (length % 2 == 1):
		return 0
	mid = math.floor(length / 2)

	for i in range(0, mid):
		if (x_str[i] != x_str[mid + i]):
			return 0
	return x

def main():
	file = open("input", "r")

	content = file.read()
	ranges = content.split(",")

	sum = 0
	for rg in ranges:
		bounds = rg.split("-")
		low = int(bounds[0])
		high = int(bounds[1])
		for x in range(low, high + 1):
			sum += check_num(x)
			
	print(sum)

main()