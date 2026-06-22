"""
# Random number generators.
/src/rng_detroix23/__main__.py
"""

from rng_detroix23 import generators, evaluation

def values_1seed() -> None:
	seed = 112
	seen: set[int] = set()
	values: list[int] = list()
	current: int = generators.middle_square(seed, 16, 6)

	while current not in seen:
		seen.add(current)
		values.append(current)
	
		current = generators.middle_square(current, 16, 6)

	print(values[:50])

	law: dict[int, float] = evaluation.list_to_law(values)

	print(evaluation.probabilities(law))

	return

def seed_lengths() -> None:
	for seed in range(1, 1000):
		current: int = generators.middle_square(seed, 16, 6)
		seen: set[int] = set()
		while current not in seen:
			seen.add(current)
			current = generators.middle_square(current, 16, 6)
			# print(current, end="; ")

		print(f"- seed={seed}; l={len(seen)};")

	return

def main() -> None:
	"""
	Main entry point for testing random number generators.
	"""
	values_1seed()

	return

main()
