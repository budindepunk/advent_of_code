
def main():
	file = open("input", "r")

	digits = 12
	joltage = 0
	for line in file:
		
		lgth = len(line)
		linesum = 0
		
		checkpoint = 0
		# find digit by digit
		for x in range(digits):
			highest = 0
			for i in range(checkpoint, lgth - digits + x):
				if int(line[i]) > highest:
					highest = int(line[i])
					checkpoint = i + 1		
			linesum = linesum * 10 + highest

		# print(linesum)
		joltage += linesum
	
	print("total: " + str(joltage))
			
main()