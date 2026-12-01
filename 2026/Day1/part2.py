import sys
from parser import parse_file
from part1 import get_filename,parse_file,bucket_sort,product_all

def main():
	file_name = get_filename()

	data = parse_file(file_name)
	data_len = len(data)

	data = bucket_sort(data)
	nums = least_freq(data,data_len,3)
	prod = product_all(nums)
	print(prod)

def least_freq(data,data_len,k):
	res = []

	added = 0
	for i in range(1,data_len + 1):
		if i in data:
			for val in data[i]:
				res.append(val)
				added += 1
				if added == k:
					return res


if __name__ == '__main__':
	main()
