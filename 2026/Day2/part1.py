import sys
from parser import parse_file

def main():
	fname = get_fname()
	data = parse_file(fname)
	steps = calc_steps(data,'roygbv')
	print(steps)

def get_fname():
	try:
		return sys.argv[1]
	except IndexError:
		sys.exit('File name not provided')

def calc_steps(instruction,waypoint):
	steps = 0
	pos = waypoint[0]

	for dest in instruction:
		steps += calc_dist(pos,dest,waypoint)
		pos = dest

	return steps

def calc_dist(src,dest,path):
	idx_map = { val:idx for idx,val in enumerate(path) }
	plen = len(path)

	src = idx_map[src]
	dest = idx_map[dest]

	dist = None

	if src < dest:
		dist = dest - src
	else:
		dist = (plen - src) + dest

	return dist

if __name__ == '__main__':
	main()
