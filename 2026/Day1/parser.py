import sys

def parse_file(file_name):
	try:
		with open(file_name,'r') as ifile:
			data = [int(line) for line in ifile]
			return data
	except FileNotFoundError:
		sys.exit('File Not Found.')
