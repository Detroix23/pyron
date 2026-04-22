"""
# Random number generators.
/src/rng_detroix23/generators.py
"""

class MiddleSquare:
	"""
	# Von Neumann `MiddleSquare` method.
	"""
	_seed: int
	_current: int
	_size: int
	_slice: tuple[int, int]

	def __init__(
		self, 
		seed: int, 
		size: int = 8, 
		slice: tuple[int, int] = (2, 6)
	) -> None:
		self._seed = seed
		self._current = seed
		self._size = size
		self._slice = slice

	def get_seed(self) -> int:
		return self._seed

	def get_current(self) -> int:
		return self._current

	def step(self) -> int:
		self._current = int(str(self.get_current() * self.get_current())
			.zfill(self._size)[self._slice[0]: self._slice[1] + 1])
		return self._current


