def sort_on(frequency: tuple[str, int]) -> int:
	return frequency[1]

def words_count(word:str) ->int:
	num_words = len(word.split())
	return num_words

def char_count(text:str) -> dict[str, int]:
	char_dict: dict[str, int] = {}
	for char in text:
		lowered = char.lower()
		if lowered in char_dict:
			char_dict[lowered] += 1
		else:
			char_dict[lowered] = 1
	return char_dict

def chars_dict_to_sorted_list(char_dict: dict[str,int]) -> list[tuple[str, int]]:
	sorted_chars = []
	chars_list = []
	for char in char_dict:
		chars_list.append((char, char_dict[char]))
	sorted_chars = sorted(chars_list, reverse=True, key=sort_on)
	return sorted_chars
	
