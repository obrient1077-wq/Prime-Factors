from prime import generate_prime_factors
import pytest
def test_generate_prime_factors(): 
    
    # Test with a non-integer input (should raise TypeError)
    with pytest.raises(TypeError):
        generate_prime_factors("not an integer")


assert generate_prime_factors(1) == []