"""
Problem
Write a simple text editor that stores and displays a string of characters using the positional
list ADT, together with a cursor object that highlights a position in this string. A simple
interface is to print the string and then to use a second line of output to underline the position
of the cursor.
Your editor should support the following operations:
● left: Move cursor left one character (do nothing if at beginning).
● right: Move cursor right one character (do nothing if at end).
● insert c: Insert the character c just after the cursor.
● delete: Delete the character just after the cursor (do nothing at end).
P-1
An array A is sparse if most of its entries are empty (i.e., None). A list L can be used to
implement such an array efficiently. In particular, for each nonempty cell A[i], we can store an
entry (i,e) in L, where e is the element stored at A[i]. This approach allows us to represent A
using O(m) storage, where m is the number of nonempty entries in A. Provide such a
SparseArray class that minimally supports methods __getitem__ (j) and __setitem__ (j, e) to
provide standard indexing operations. Analyze the efficiency of these methods.
P-2
Although we have used a doubly linked list to implement the positional list ADT, it is possible
to support the ADT with an array-based implementation. The key is to use the composition
pattern and store a sequence of position items, where each item stores an element as well
as that element’s current index in the array. Whenever an element’s place in the array is
changed, the recorded index in the position must be updated to match. Given a complete
class providing such an array-based implementation of the positional list ADT. What is the
efficiency of the various operations?
P-3
Implement a CardHand class that supports a person arranging a group of cards in his or her
hand. The simulator should represent the sequence of cards using a single positional list
ADT so that cards of the same suit are kept together. Implement this strategy by means of
four “fingers” into the hand, one for each of the suits of hearts, clubs, spades, and diamonds,
so that adding a new card to the person’s hand or playing a correct card from the hand can
be done in constant time.
The class should support the following methods:
● add_card(r, s): Add a new card with rank r and suit s to the hand.
● play(s): Remove and return a card of suit s from the player’s hand; if there is no card
of suit s, then remove and return an arbitrary card from the hand.
● __iter__(): Iterate through all cards currently in the hand.
● all_of_suit(s): Iterate through all cards of suit s that are currently in the hand
"""


#P-3
class PositionalList:

	class _Node:
		__slots__ = "element", "prev", "next"

		def __init__(self, element, prev=None, next=None):
			self.element = element
			self.prev = prev
			self.next = next

	class Position:
		def __init__(self, container, node):
			self._container = container
			self._node = node

		def element(self):
			return self._node.element

	def __init__(self):
		self._header = self._Node(None)
		self._trailer = self._Node(None)
		self._header.next = self._trailer
		self._trailer.prev = self._header
		self._size = 0

	def __len__(self):
		return self._size

	def is_empty(self):
		return self._size == 0

	def _validate(self, position):
		if position is None or position._container is not self:
			raise ValueError("invalid position")
		return position._node

	def _make_position(self, node):
		if node is self._header or node is self._trailer:
			return None
		return self.Position(self, node)

	def first(self):
		return self._make_position(self._header.next)

	def last(self):
		return self._make_position(self._trailer.prev)

	def before(self, position):
		node = self._validate(position)
		return self._make_position(node.prev)

	def after(self, position):
		node = self._validate(position)
		return self._make_position(node.next)

	def _insert_between(self, element, predecessor, successor):
		node = self._Node(element, predecessor, successor)
		predecessor.next = node
		successor.prev = node
		self._size += 1
		return self._make_position(node)

	def add_first(self, element):
		return self._insert_between(element, self._header, self._header.next)

	def add_last(self, element):
		return self._insert_between(element, self._trailer.prev, self._trailer)

	def add_before(self, position, element):
		node = self._validate(position)
		return self._insert_between(element, node.prev, node)

	def add_after(self, position, element):
		node = self._validate(position)
		return self._insert_between(element, node, node.next)

	def delete(self, position):
		node = self._validate(position)
		predecessor = node.prev
		successor = node.next
		predecessor.next = successor
		successor.prev = predecessor
		self._size -= 1
		element = node.element
		node.prev = node.next = node.element = None
		return element

	def __iter__(self):
		cursor = self.first()
		while cursor is not None:
			yield cursor.element()
			cursor = self.after(cursor)


class CardHand:

	SUITS = ("hearts", "clubs", "spades", "diamonds")

	def __init__(self):
		self._cards = PositionalList()
		self._fingers = {suit: None for suit in self.SUITS}

	def _card(self, rank, suit):
		return (rank, suit)

	def _position_of_suit_start(self, suit):
		suit_index = self.SUITS.index(suit)
		for previous_suit in reversed(self.SUITS[:suit_index]):
			if self._fingers[previous_suit] is not None:
				return self._cards.after(self._fingers[previous_suit])
		return self._cards.first()

	def _position_of_suit_end(self, suit):
		return self._fingers[suit]

	def _position_before_suit(self, suit):
		suit_index = self.SUITS.index(suit)
		for next_suit in self.SUITS[suit_index + 1:]:
			if self._fingers[next_suit] is not None:
				return self._position_of_suit_start(next_suit)
		return None

	def add_card(self, rank, suit):
		if suit not in self.SUITS:
			raise ValueError("suit must be hearts, clubs, spades, or diamonds")

		card = self._card(rank, suit)
		finger = self._fingers[suit]

		if finger is not None:
			self._fingers[suit] = self._cards.add_after(finger, card)
			return

		before = self._position_before_suit(suit)
		if before is None:
			if self._cards.is_empty():
				self._fingers[suit] = self._cards.add_first(card)
			else:
				self._fingers[suit] = self._cards.add_last(card)
		else:
			self._fingers[suit] = self._cards.add_before(before, card)

	def play(self, suit):
		if suit not in self.SUITS:
			raise ValueError("suit must be hearts, clubs, spades, or diamonds")
		if self._cards.is_empty():
			raise IndexError("hand is empty")

		finger = self._fingers[suit]

		if finger is not None:
			previous = self._cards.before(finger)
			if previous is not None and previous.element()[1] == suit:
				new_finger = previous
			else:
				new_finger = None
			removed = self._cards.delete(finger)
			self._fingers[suit] = new_finger
			return removed

		first_card = self._cards.first()
		removed = self._cards.delete(first_card)
		for tracked_suit in self.SUITS:
			if self._fingers[tracked_suit] is first_card:
				self._fingers[tracked_suit] = None
		return removed

	def __iter__(self):
		return iter(self._cards)

	def all_of_suit(self, suit):
		if suit not in self.SUITS:
			raise ValueError("suit must be hearts, clubs, spades, or diamonds")

		if self._fingers[suit] is None:
			return

		start = self._position_of_suit_start(suit)
		end = self._position_of_suit_end(suit)

		current = start
		while current is not None:
			yield current.element()
			if current is end:
				break
			current = self._cards.after(current)


if __name__ == "__main__":
	hand = CardHand()
	hand.add_card(7, "hearts")
	hand.add_card(2, "clubs")
	hand.add_card(10, "hearts")
	hand.add_card(4, "spades")
	hand.add_card(9, "diamonds")

	print("All cards:")
	for card in hand:
		print(card)

	print("Hearts:")
	for card in hand.all_of_suit("hearts"):
		print(card)

	print("Played:", hand.play("hearts"))
