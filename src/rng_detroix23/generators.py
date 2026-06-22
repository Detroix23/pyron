"""
# Random number generators.
/src/rng_detroix23/generators.py
"""
import sympy

def middle_square(
	n: int,
	size: int = 8,
	radius: int = 2
) -> int:
	"""
	Von Neumann `MiddleSquare` method.
	"""
	return int(str(n * n).zfill(size)[size // 2 - radius: size // 2 + radius])
	
def linear_congruential(
	n: int,
	a: int,
	b: int,
	m: int,
) -> int:
	"""
	Arguments:
		`n` (`int`): previous number;
		`a` (`int`): multiplicative factor;
		`b` (`int`): addition weight;
		`m` (`int`): modulo;
		
	Returns:
	
	```
	(a * n + b) % m
	```
	"""
	return (a * n + b) % m

def blum_blum_shub(
	n: int,
	q: int,
	p: int,
	power: int = 2,
) -> int:
	"""
	Arguments:
		`n` (`int`): previous number;
		`q` (`int`): large prime & congruent to 3 modulo 4;
		`p` (`int`): large prime & congruent to 3 modulo 4; 

	Returns:
	```
	(n ** power) % m
	```
	"""
	assert q % 4 == 3
	assert p % 4 == 3
	assert sympy.isprime(q // 2)
	assert sympy.isprime(p // 2)
		
	return (n ** power) % (q * p)

def blum_micali(
	n: int,
	g: int,
	p: int,
) -> int:
	"""
	Arguments:
		`n` (`int`): previous number;
		`g` (`int`): primitive root modulo `p`, base of the exponent;
		`p` (`int`): odd prime;

	Returns:
	```

	```
	"""
	assert p % 2 == 1
	assert sympy.isprime(p)
	assert sympy.is_primitive_root(g, p)

	return (g ** n) % p
