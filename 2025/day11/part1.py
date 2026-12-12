def take_path(devices, key: str):
	ret = 0
	if "out" in devices[key]:
		return 1
	for path in devices[key]:
		ret += take_path(devices, path)
	return ret

def main():
	file = open("input", "r")

	devices = {}
	for line in file:
		line = line[:-1]
		line = line.split(":")
		k = line[0]
		v = line[1].split(" ")
		v.remove("")
		v = tuple(v)
		devices[k] = v
	
	count = 0
	for path in devices["you"]:
		# print(path)
		count += take_path(devices, path)

	print(f"total paths to out: {count}")
main()