
def pop_and_check(report, i):
	new_report = report.copy()
	# print(f"new report = {new_report}")
	removed = new_report.pop(i)

	sign = 1 if int(new_report[1]) > int(new_report[0]) else -1

		# print(f"report: {report} -- sign: {sign}")
	for i in range(len(new_report) - 1):
		diff = (int(new_report[i + 1]) - int(new_report[i]))
		if diff * sign < 0 or abs(diff) > 3 or abs(diff) < 1:
			return False
	print(f"\tremoving {removed} made it valid")
	return True

def main():
	file = open("example", "r")

	valid_count = 0
	for line in file:
		line = line[:-1]
		report = line.split(" ")
		sign = 1 if int(report[1]) > int(report[0]) else -1

		counts = True
		print(f"report: {report} -- sign: {sign}")
		for i in range(len(report) - 1):
			# print(f"i = {i}")
			diff = (int(report[i + 1]) - int(report[i]))
			if diff * sign < 0 or abs(diff) > 3 or abs(diff) < 1:
				for j in range(len(report) - 1):
					counts = pop_and_check(report, j)
					if counts:
						break

		if counts:
			print("\t counts!")
			valid_count += 1
	print(f"\nvalid reports: {valid_count}")

main()