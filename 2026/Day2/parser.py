import sys

def parse_file(fname):
	data = []

	try:
		with open(fname,'r') as file:
			for line in file:
				data.append(line.rstrip())
	except FileNotFoundError:
		sys.exit('File Not Found')

	return ''.join(data)
