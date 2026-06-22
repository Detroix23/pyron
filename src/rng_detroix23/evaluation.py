"""
# Random number generators.
/src/rng_detroix23/evaluation.py
"""

class ProbabilityStatistics:
    """
    # Named tuple storing `ProbabilityStatistics`.
    """
    expected: float
    variance: float

    def __init__(
        self,
        expected: float,
        variance: float,
    ) -> None:
        """
        Instantiate the named tuple.
        """
        self.expected = expected
        self.variance = variance

        return
    
    def __str__(self) -> str:
        """
        Returns a human readable information card.
        """    
        return f"""Probability statistics:
- expected: E={self.expected};
- variance: V={self.variance}.
"""

def list_to_law(values: list[int]) -> dict[int, float]:
    """
    Convert the `list` `values` to a `dict` of probability for each value.
    """
    law: dict[int, float] = {}

    for value in values:
        if value in law:
            law[value] += 1
        else:
            law[value] = 1
    
    return {value: count / len(values) for value, count in law.items()}

def probabilities(law: dict[int, float]) -> ProbabilityStatistics:
    """
    Compute, for `law`:
    - expected value;
    - variance.
    """
    expected: float = sum(
        value * probability
        for value, probability in law.items()
    )

    variance: float = sum(
        probability * (value - expected) * (value - expected)
        for value, probability in law.items()
    )

    return ProbabilityStatistics(
        expected,
        variance,
    )


def analyze(values: list[int]) -> None:
    """
    Analyze the data set `values` and prints statistics.
    """
    print(f"Values (l={len(values)}): ")
    print(values[:50])

    law: dict[int, float] = list_to_law(values)

    print(probabilities(law))

    return
