def generate_prime_factors(n: int) -> list[int]:
    """
    Generate a list of prime factors for a given integer.

    Parameters:
        n (int): The integer to factorize.

    Returns:
        list[int]: A list of prime factors in ascending order.
                   Returns an empty list for n in {-1, 0, 1}.
    """
    # Validate input type
    if not isinstance(n, int):
        raise TypeError("Input must be an integer.")

    # Handle special cases
    if abs(n) in (0, 1):
        return []

    factors = []
    num = abs(n)  # Work with positive value for factorization

    # Extract factors of 2
    while num % 2 == 0:
        factors.append(2)
        num //= 2

    # Extract odd factors
    divisor = 3
    while divisor * divisor <= num:
        while num % divisor == 0:
            factors.append(divisor)
            num //= divisor
        divisor += 2  # Only check odd numbers

    # If remaining num is a prime > 2
    if num > 1:
        factors.append(num)

    return factors


# Example usage (only runs when executed directly, not on import)
if __name__ == "__main__":
    test_numbers = [1, 2, 3, 4, 5, 6, 8, 9]
    for number in test_numbers:
        print(f"Prime factors of {number}: {generate_prime_factors(number)}")