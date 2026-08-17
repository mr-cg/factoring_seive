import math
from dataclasses import dataclass, field
from typing import Dict, List, Optional


@dataclass
class SieveState:
    max_n: int = 100
    current_prime: Optional[int] = 2
    processed_primes: List[int] = field(default_factory=list)
    factors_found: Dict[int, List[int]] = field(default_factory=dict)
    finished: bool = False

    def __post_init__(self):
        self.max_n = max(2, int(self.max_n))
        if not self.factors_found:
            self.factors_found = {n: [] for n in range(1, self.max_n + 1)}
        if self.current_prime is None and not self.finished:
            self.current_prime = 2

    @staticmethod
    def is_prime_number(n: int) -> bool:
        if n < 2:
            return False
        if n == 2:
            return True
        if n % 2 == 0:
            return False
        limit = int(math.sqrt(n))
        for d in range(3, limit + 1, 2):
            if n % d == 0:
                return False
        return True

    def _next_prime_after(self, n: int) -> Optional[int]:
        for candidate in range(n + 1, self.max_n + 1):
            if self.is_prime_number(candidate):
                return candidate
        return None

    def step(self) -> Optional[int]:
        """Process one prime and add it to every multiple of that prime.

        Returns the processed prime, or None if already finished.
        """
        if self.finished or self.current_prime is None:
            return None

        p = self.current_prime
        if p not in self.processed_primes:
            self.processed_primes.append(p)

        for multiple in range(2 * p, self.max_n + 1, p):
            if p not in self.factors_found[multiple]:
                self.factors_found[multiple].append(p)

        nxt = self._next_prime_after(p)
        if nxt is None:
            self.current_prime = None
            self.finished = True
        else:
            self.current_prime = nxt

        return p

    def run_to_end(self) -> None:
        while not self.finished:
            self.step()

    def reset(self, max_n: Optional[int] = None) -> None:
        if max_n is not None:
            self.max_n = max(2, int(max_n))
        self.current_prime = 2
        self.processed_primes = []
        self.factors_found = {n: [] for n in range(1, self.max_n + 1)}
        self.finished = False

    def prime_factor_bands(self, n: int) -> List[int]:
        """Return the distinct processed prime divisors currently visualized for n."""
        return list(self.factors_found.get(n, []))

    def primes_up_to_n(self) -> List[int]:
        return [n for n in range(2, self.max_n + 1) if self.is_prime_number(n)]
