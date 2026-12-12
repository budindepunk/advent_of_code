# using cache avoids checking the same thing many times.
# made it go from many many minutes (hours?) to nothing.
# (had to make dictionary global because its unhashable)
# https://en.wikipedia.org/wiki/Memoization

from functools import cache

@cache
def take_path(key: str, target: str):
	ret = 0
	if key == "out":
		return 0
	if target in devices[key]:
		return 1
	for path in devices[key]:
		ret += take_path(path, target)
	return ret

def main():
	file = open("input", "r")

	global devices
	devices = {}
	for line in file:
		line = line[:-1]
		line = line.split(":")
		k = line[0]
		v = line[1].split(" ")
		v.remove("")
		v = tuple(v)
		devices[k] = v

	##### svr -> fft -> dac -> out
	svr_to_fft = 0
	for path in devices["svr"]:
		svr_to_fft += take_path(path, "fft")

	fft_to_dac = 0
	for path in devices["fft"]:
		fft_to_dac += take_path(path, "dac")

	dac_to_out = 0
	for path in devices["dac"]:
		dac_to_out += take_path(path, "out")

	total = svr_to_fft * fft_to_dac * dac_to_out
	print(f"svr -> dac -> fft -> out : {total}")

	
	##### svr -> dac -> fft -> out
	svr_to_dac = 0
	for path in devices["svr"]:
		svr_to_dac += take_path(path, "dac")

	dac_to_fft = 0
	for path in devices["dac"]:
		dac_to_fft += take_path(path, "fft")

	fft_to_out = 0
	for path in devices["fft"]:
		fft_to_out += take_path(path, "out")

	total2 = svr_to_dac * dac_to_fft * fft_to_out
	print(f"svr -> fft -> dac -> out : {total2}")

	all = total + total2
	print(f"total + total2 = {all}")

main()

