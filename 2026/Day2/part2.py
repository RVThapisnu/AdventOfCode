from part1 import get_fname,calc_steps,calc_dist
from parser import parse_file

def main():
	waypoint = 'roygbv'

	fname = get_fname()
	data = parse_file(fname)
	data = longest_route(data,waypoint)

	steps = calc_steps(data,waypoint)
	print(steps)

def longest_route(route,path):
	init_order = list(route)
	new_order = []

	src = path[0]

	while len(init_order):
		# l is just a alter of x
		init_order.sort(key = lambda l:calc_dist(src,l,path))
		src = init_order.pop()
		new_order.append(src)

	route = ''.join(new_order)

	return route

if __name__ == '__main__':
	main()
