"""
#243  Count Primes (Sieve)   [Medium | Should]
Category : Math & Number Theory  ->  Number Basics / Primes / Power
Link     : https://leetcode.com/problems/count-primes/
Problem  : Count the prime numbers strictly less than n.

How to run (open a terminal inside the "python" folder):
    python3 04_math_and_number_theory/243_count_primes_sieve.py
"""

# ---------------- Approach 1: Brute Force (trial division) ----------------
# Idea: for every number test whether any divisor from 2 up to its square root divides it.
# Time: O(n * sqrt(n))   Space: O(1)
def count_primes_brute(n):
    count = 0
    for number in range(2, n):
        is_prime = True
        divisor = 2
        while divisor * divisor <= number:
            if number % divisor == 0:
                is_prime = False
                break
            divisor += 1
        if is_prime:
            count += 1
    return count


# ---------------- Approach 2: Optimal (Sieve of Eratosthenes) ----------------
# Idea: assume every number is prime, then for each prime p cross out its multiples
#       (starting from p*p, because smaller multiples were crossed out by smaller primes).
# Time: O(n log log n)   Space: O(n)
def count_primes_optimal(n):
    if n < 3:
        return 0
    is_prime = [True] * n
    is_prime[0] = is_prime[1] = False
    p = 2
    while p * p < n:
        if is_prime[p]:
            for multiple in range(p * p, n, p):
                is_prime[multiple] = False  # a multiple of p is not prime
        p += 1
    return sum(is_prime)


# ---------------- Test ----------------
if __name__ == "__main__":
    for n in (10, 0, 1, 100):               # expected 4, 0, 0, 25
        print("Brute  :", count_primes_brute(n))
        print("Optimal:", count_primes_optimal(n))
