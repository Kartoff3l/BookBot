import sys
from stats import chars_dict_to_sorted_list
from stats import char_count
from stats import words_count
def get_book_text(file_path:str) -> str:
	with open(file_path) as f:
		file_contents = f.read()
	return file_contents

def print_report(file_path, word_count, chars_list):
	print("============ BOOKBOT ============")
	print(f"Analyzing book found at {file_path}")
	print(f"----------- Word Count ----------")
	print(f"Found {word_count} total words")
	print("--------- Character Count -------")
	for char, frequency in chars_list:
		if char.isalpha():
			print(f"{char}: {frequency}")
	print("============= END ===============")
def main():
	if len(sys.argv) < 2:
		print("Usage: python3 main.py <path_to_book>")
		sys.exit(1)
	file_path = sys.argv[1]
	book_contents = get_book_text(file_path)
	words = words_count(book_contents)
	chars = chars_dict_to_sorted_list(char_count(book_contents))
	print_report(file_path, words, chars)

main()
