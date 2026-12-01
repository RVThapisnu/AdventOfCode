import sys
from parser import parse_file

def main():
	file_name = get_filename()

	data = parse_file(file_name)
	data_len = len(data)

	data = bucket_sort(data)
	nums = most_freq(data,data_len,3)
	prod = product_all(nums)
	print(prod)

def get_filename():
	try:
		return sys.argv[1]
	except IndexError:
		sys.exit("There is no file name.")

def frequency_table(data):
	freq = {}
	for v in data:
		freq[v] = freq.get(v,0) + 1
	return freq

def bucket_sort(data):
	freq = frequency_table(data)
	buckets = {}

	for key,val in freq.items():
		if val not in buckets:
			buckets[val] = []
		buckets[val].append(key)

	return buckets

def most_freq(data,data_len,k):
	res = []

	added = 0
	for i in range(data_len + 1,1,-1):
		if i in data:
			for val in data[i]:
				res.append(val)
				added += 1
				if added == k:
					return res

def product_all(nums):
	res = 1 if len(nums) else 0
	for i in nums:
		res *= i
	return res

if __name__ == '__main__':
	main()
