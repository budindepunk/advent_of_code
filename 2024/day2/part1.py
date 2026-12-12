def main():
	file = open("input", "r")

	valid_count = 0
	for line in file:
		line = line[:-1]
		report = line.split(" ")
		sign = 1 if int(report[1]) > int(report[0]) else -1

		# print(f"report: {report} -- sign: {sign}")

		counts = True
		for i in range(len(report) - 1):
			diff = (int(report[i + 1]) - int(report[i]))
			# print(f"diff between {report[i]} and {report[i + 1]} = {diff}.")
			if diff * sign < 0: # same sign?
				counts = False
				# print(f"\tchange in direction after {report[i]}")
				break
			elif abs(diff) > 3 or abs(diff) < 1:
				# print(f"\tdiff too big/small: {diff}")
				counts = False
				break
		if counts:
			# print("\tvalid")
			valid_count += 1
	print(f"\nvalid reports: {valid_count}")

main()