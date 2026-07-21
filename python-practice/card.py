"""Describe a method for performing a card shuffle of a list of
2n elements by converting it into two lists.

A card shuffle cuts a list L into two halves, L1 and L2, then merges
them by taking the first element of L1, the first element of L2, the
second element of L1, the second element of L2, and so on.
"""


def card_shuffle(items):
	if len(items) % 2 != 0:
		raise ValueError("card_shuffle needs a list with an even number of elements")

	middle = len(items) // 2
	left_half = items[:middle]
	right_half = items[middle:]

	shuffled = []
	for left_item, right_item in zip(left_half, right_half):
		shuffled.append(left_item)
		shuffled.append(right_item)

	return shuffled


if __name__ == "__main__":
	cards = [1, 2, 3, 4, 5, 6, 7, 8]
	print(card_shuffle(cards))



