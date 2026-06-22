"""
# Random number generators.
/src/rng_detroix23/__main__.py
"""

from rng_detroix23 import generators, evaluation

MILESTONES: set[int] = set(10 ** index for index in range(5, 50))

def values_seed_linear_congruential() -> None:
	print("\n## Values from seed: `linear_congruential`.")
	seed = 113235
	seen: set[int] = set()
	values: list[int] = list()
	current: int = seed

	while current not in seen and len(values) < 500000:
		seen.add(current)
		values.append(current)
	
		current = generators.linear_congruential(current, 5688792, 21302, 2930102939)

	evaluation.analyze(values)

	return

def values_seed_middle_square() -> None:
	print("\n## Values from seed: `middle_square`.")
	seed = 112
	seen: set[int] = set()
	values: list[int] = list()
	current: int = seed

	while current not in seen:
		seen.add(current)
		values.append(current)
	
		current = generators.middle_square(current, 16, 6)

	evaluation.analyze(values)

	return

def values_seed_blum_blum_shub() -> None:
	print("\n## Values from seed: `blum_blum_shub`.")
	seed = 112
	seen: set[int] = set()
	values: list[int] = list()
	current: int = seed

	while current not in seen:
		seen.add(current)
		values.append(current)
		if len(values) in MILESTONES:
			print(f"(?) l{len(values)}")

		current = generators.blum_blum_shub(current, 11, 23, 2)

	evaluation.analyze(values)

	return

def values_seed_blum_micali() -> None:
	print("\n## Values from seed: `blum_micali`.")
	seed = 112
	seen: set[int] = set()
	values: list[int] = list()
	current: int = seed

	while current not in seen:
		seen.add(current)
		values.append(current)
		if len(values) in MILESTONES:
			print(f"(?) l{len(values)}")

		current = generators.blum_micali(current, 26, 14251)

	evaluation.analyze(values)

	return

def seed_lengths_middle_square() -> None:
	for seed in range(1, 1000):
		current: int = seed
		seen: set[int] = set()
		while current not in seen:
			seen.add(current)
			current = generators.linear_congruential(current, 16, 6, 50)
			# print(current, end="; ")

		print(f"- seed={seed}; l={len(seen)};")

	return

def seed_lengths_blum_blum_shub() -> None:
	for seed in range(1, 1000):
		current: int = seed
		seen: set[int] = set()
		while current not in seen:
			seen.add(current)
			current = generators.blum_blum_shub(current, 11, 23, 2)
			# print(current, end="; ")

		print(f"- seed={seed}; l={len(seen)};")

	return


def main() -> None:
	"""
	Main entry point for testing random number generators.
	"""
	print("\n# Pyron: random number generation, custom made in Python.\n")

	#values_seed_linear_congruential()

	#values_seed_middle_square()

	#values_seed_blum_blum_shub()

	values_seed_blum_micali()

	#seed_lengths()

	#seed_lengths_blum_blum_shub()

	return

main()
