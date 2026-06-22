"""
# Random number generators.
/src/rng_detroix23/generators.py
"""

def middle_square(
	n: int,
	size: int = 8,
	radius: int = 2
) -> int:
	"""
	# Von Neumann `MiddleSquare` method.
	"""
	return int(str(n * n).zfill(size)[size // 2 - radius: size // 2 + radius])
	
