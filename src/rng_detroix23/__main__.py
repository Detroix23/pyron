"""
# Random number generators.
/src/rng_detroix23/__main__.py
"""

from rng_detroix23 import generators

def main() -> None:
	"""
	Main entry point for testing random number generators.
	"""

	for seed in range(1, 1000):
		ms = generators.MiddleSquare(seed, 8, (2, 6))
		current: int = seed
		seen: set[int] = set()
		while current not in seen:
			seen.add(current)
			current = ms.step()
			# print(current, end="; ")
		
		print(f"Seed: {seed}, L: {len(seen)}.")


main()
