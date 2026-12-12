import math
import re

def check_num(x: int):
	x_str = str(x)
	# if matches return x
	search = re.fullmatch(r'^([0-9]*)(\1)+$', x_str) 
	if (search):
		return x
	return 0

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
			
	print("sum = " + str(sum))

main()