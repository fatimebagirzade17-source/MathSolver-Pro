from mathsolver.primes import is_prime
from mathsolver.factorial import factorial

def test_functions():
    # Bizim sadə ədəd funksiyamızı yoxlayır
    assert is_prime(7) == True
    assert is_prime(4) == False
    
    # Bizim faktorial funksiyamızı yoxlayır
    assert factorial(5) == 120
    assert factorial(0) == 1
    print("Təbriklər! Bütün testlər uğurla keçdi!")

if __name__ == "__main__":
	test_functions()