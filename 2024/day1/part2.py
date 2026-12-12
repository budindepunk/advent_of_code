def main():
	file = open("input", "r")

	a = []
	b = []

	for line in file:
		nums = line.split("   ")
		a.append(int(nums[0]))
		b.append(int(nums[1]))
	
	a.sort()
	b.sort()
	total = 0
	for i in a:
		count = 0
		for j in b:
			if i == j:
				count += 1
		total += i * count

	print(f"total: {total}")
main()