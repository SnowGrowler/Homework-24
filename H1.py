def is_prime(n):
    """Returns True if n is a prime number, else False."""
    if n < 2:
        return False
    for i in range(2, int(n**0.5)+1):
        if n % i == 0:
            return False
    return True

def find_two_digit_primes():
    """Finds and returns a list of all two-digit primes."""
    primes = []
    for num in range(10, 100):
        if is_prime(num):
            primes.append(num)
    return primes

if __name__ == "__main__":
    primes = find_two_digit_primes()
    print("Two-digit prime numbers are:")
    print(primes)