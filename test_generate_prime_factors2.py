from prime import generate_prime_factors
import pytest
def test_generate_prime_factors(): 

    # Test with an integer input (should work correctly)
    assert generate_prime_factors(1) == [2, 2, 3]
   