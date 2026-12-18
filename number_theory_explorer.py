# Number Theory Explorer
# A set of tools for primes, GCD/LCM, perfect numbers, Collatz sequences and base conversion.

import time
import math


# ===========================
# CORE TOOLS
# ===========================

def is_prime(n):
    """Check if a number is prime."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True


def gcd(a, b):
    """Compute the Greatest Common Divisor using Euclid's algorithm."""
    while b:
        a, b = b, a % b
    return a


def lcm(a, b):
    """Compute the Least Common Multiple."""
    return abs(a * b) // gcd(a, b)


def find_perfect_numbers(limit):
    """Find all perfect numbers up to the given limit."""
    perfects = []
    for num in range(2, limit + 1):
        divisors_sum = sum(i for i in range(1, num // 2 + 1) if num % i == 0)
        if divisors_sum == num:
            perfects.append(num)
    return perfects


def collatz_sequence(n):
    """Generate the full Collatz sequence starting from n."""
    sequence = [n]
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        sequence.append(n)
    return sequence


def collatz_steps(n):
    """Return the number of steps to reach 1 in the Collatz sequence."""
    count = 0
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        count += 1
    return count


def convert_base(number, base):
    """Convert an integer to a given base (2-36). Returns a string."""
    if base < 2 or base > 36:
        raise ValueError("Base must be between 2 and 36.")
    if number == 0:
        return "0"

    digits = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    negative = False
    if number < 0:
        negative = True
        number = -number

    result = ""
    while number > 0:
        result = digits[number % base] + result
        number //= base

    return "-" + result if negative else result


# ===========================
# OPTIONAL EXTENSIONS
# ===========================

def sieve_of_eratosthenes(n):
    """Return list of primes up to n using the Sieve of Eratosthenes."""
    if n < 2:
        return []
    is_prime_arr = [True] * (n + 1)
    is_prime_arr[0] = is_prime_arr[1] = False
    for i in range(2, int(math.sqrt(n)) + 1):
        if is_prime_arr[i]:
            for j in range(i * i, n + 1, i):
                is_prime_arr[j] = False
    return [i for i, val in enumerate(is_prime_arr) if val]


def plot_collatz_lengths(max_start, save_path="collatz_lengths.png"):
    """Plot the length of Collatz sequences for start values 1..max_start."""
    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib not installed. Install it with: pip install matplotlib")
        return

    lengths = [collatz_steps(i) for i in range(1, max_start + 1)]
    plt.figure(figsize=(10, 6))
    plt.plot(range(1, max_start + 1), lengths, marker='o', markersize=3, linestyle='-', color='steelblue')
    plt.title("Collatz Sequence Lengths (1 to {})".format(max_start))
    plt.xlabel("Starting Value")
    plt.ylabel("Steps to Reach 1")
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(save_path, dpi=150)
    print("Plot saved to: {}".format(save_path))


def toy_rsa_example():
    """A simplified toy RSA encryption/decryption example for educational purposes."""
    print("\n--- Toy RSA Example ---")
    print("Using small primes for educational purposes only.\n")

    p = 61
    q = 53
    n = p * q
    phi = (p - 1) * (q - 1)

    e = 17
    while gcd(e, phi) != 1:
        e += 2

    d = pow(e, -1, phi)

    print("Prime p: {}".format(p))
    print("Prime q: {}".format(q))
    print("n = p * q: {}".format(n))
    print("phi(n): {}".format(phi))
    print("Public exponent e: {}".format(e))
    print("Private exponent d: {}".format(d))

    message = ord(input("Enter a single character to encrypt: "))
    encrypted = pow(message, e, n)
    decrypted = pow(encrypted, d, n)

    print("Original character: '{}' (ASCII {})".format(chr(message), message))
    print("Encrypted: {}".format(encrypted))
    print("Decrypted: '{}' (ASCII {})".format(chr(decrypted), decrypted))


# ===========================
# MENU SYSTEM
# ===========================

def display_menu():
    """Display the main menu."""
    print("\n" + "=" * 50)
    print("       NUMBER THEORY EXPLORER")
    print("=" * 50)
    print("1. Prime Checker")
    print("2. GCD Calculator")
    print("3. LCM Calculator")
    print("4. Perfect Numbers Finder")
    print("5. Collatz Sequence Generator")
    print("6. Base Converter")
    print("7. Sieve of Eratosthenes (with timing)")
    print("8. Collatz Length Plot")
    print("9. Toy RSA Example")
    print("10. Run All Tests")
    print("0. Exit")
    print("-" * 50)


def run_tests():
    """Run tests against known values to verify correctness."""
    print("\n--- Running Tests ---\n")
    passed = 0
    total = 0

    # Test is_prime
    total += 1
    assert is_prime(2) == True, "Test failed: is_prime(2)"
    assert is_prime(3) == True, "Test failed: is_prime(3)"
    assert is_prime(4) == False, "Test failed: is_prime(4)"
    assert is_prime(17) == True, "Test failed: is_prime(17)"
    assert is_prime(18) == False, "Test failed: is_prime(18)"
    assert is_prime(97) == True, "Test failed: is_prime(97)"
    assert is_prime(1) == False, "Test failed: is_prime(1)"
    assert is_prime(0) == False, "Test failed: is_prime(0)"
    print("[PASS] is_prime - all sub-tests passed")
    passed += 1

    # Test gcd
    total += 1
    assert gcd(12, 8) == 4, "Test failed: gcd(12, 8)"
    assert gcd(100, 75) == 25, "Test failed: gcd(100, 75)"
    assert gcd(7, 13) == 1, "Test failed: gcd(7, 13)"
    assert gcd(0, 5) == 5, "Test failed: gcd(0, 5)"
    print("[PASS] gcd - all sub-tests passed")
    passed += 1

    # Test lcm
    total += 1
    assert lcm(4, 6) == 12, "Test failed: lcm(4, 6)"
    assert lcm(3, 5) == 15, "Test failed: lcm(3, 5)"
    assert lcm(12, 18) == 36, "Test failed: lcm(12, 18)"
    print("[PASS] lcm - all sub-tests passed")
    passed += 1

    # Test perfect numbers
    total += 1
    perfects = find_perfect_numbers(10000)
    assert perfects == [6, 28, 496, 8128], "Test failed: perfect numbers"
    print("[PASS] perfect numbers - found [6, 28, 496, 8128]")
    passed += 1

    # Test collatz_sequence
    total += 1
    assert collatz_sequence(6) == [6, 3, 10, 5, 16, 8, 4, 2, 1], "Test failed: collatz(6)"
    assert collatz_sequence(1) == [1], "Test failed: collatz(1)"
    assert len(collatz_sequence(7)) == 17, "Test failed: collatz(7) length"
    print("[PASS] collatz_sequence - all sub-tests passed")
    passed += 1

    # Test collatz_steps
    total += 1
    assert collatz_steps(1) == 0, "Test failed: collatz_steps(1)"
    assert collatz_steps(6) == 8, "Test failed: collatz_steps(6)"
    assert collatz_steps(7) == 16, "Test failed: collatz_steps(7)"
    print("[PASS] collatz_steps - all sub-tests passed")
    passed += 1

    # Test convert_base
    total += 1
    assert convert_base(10, 2) == "1010", "Test failed: base 2"
    assert convert_base(255, 16) == "FF", "Test failed: base 16"
    assert convert_base(100, 8) == "144", "Test failed: base 8"
    assert convert_base(0, 2) == "0", "Test failed: zero"
    print("[PASS] convert_base - all sub-tests passed")
    passed += 1

    # Test sieve
    total += 1
    sieve_result = sieve_of_eratosthenes(30)
    expected = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    assert sieve_result == expected, "Test failed: sieve"
    print("[PASS] sieve_of_eratosthenes - all sub-tests passed")
    passed += 1

    print("\nResults: {}/{} test groups passed.".format(passed, total))
    if passed == total:
        print("All tests PASSED!")
    else:
        print("Some tests FAILED. Review the output above.")


def main():
    """Main interactive loop."""
    while True:
        display_menu()
        choice = input("Select an option (0-10): ").strip()

        if choice == "0":
            print("\nGoodbye! Thanks for exploring Number Theory.")
            break

        elif choice == "1":
            try:
                num = int(input("Enter a positive integer: "))
                result = "prime" if is_prime(num) else "not prime"
                print("{} is {}.\n".format(num, result))
            except ValueError:
                print("Please enter a valid integer.\n")

        elif choice == "2":
            try:
                a = int(input("Enter first integer: "))
                b = int(input("Enter second integer: "))
                print("GCD({}, {}) = {}\n".format(a, b, gcd(a, b)))
            except ValueError:
                print("Please enter valid integers.\n")

        elif choice == "3":
            try:
                a = int(input("Enter first integer: "))
                b = int(input("Enter second integer: "))
                print("LCM({}, {}) = {}\n".format(a, b, lcm(a, b)))
            except ValueError:
                print("Please enter valid integers.\n")

        elif choice == "4":
            try:
                limit = int(input("Enter upper limit: "))
                perfects = find_perfect_numbers(limit)
                if perfects:
                    print("Perfect numbers up to {}: {}".format(limit, perfects))
                else:
                    print("No perfect numbers found up to {}.".format(limit))
                print()
            except ValueError:
                print("Please enter a valid integer.\n")

        elif choice == "5":
            try:
                num = int(input("Enter a positive integer: "))
                seq = collatz_sequence(num)
                print("Collatz sequence for {}: {}".format(num, seq))
                print("Total steps: {}\n".format(len(seq) - 1))
            except ValueError:
                print("Please enter a valid integer.\n")

        elif choice == "6":
            try:
                num = int(input("Enter an integer: "))
                base = int(input("Enter target base (2-36): "))
                result = convert_base(num, base)
                print("{} in base {} is: {}\n".format(num, base, result))
            except (ValueError, Exception) as ex:
                print("Error: {}\n".format(ex))

        elif choice == "7":
            try:
                n = int(input("Find primes up to: "))
                start_time = time.time()
                primes = sieve_of_eratosthenes(n)
                elapsed = time.time() - start_time
                print("Found {} primes up to {}. Time taken: {:.6f} seconds\n".format(len(primes), n, elapsed))
            except ValueError:
                print("Please enter a valid integer.\n")

        elif choice == "8":
            try:
                max_val = int(input("Max starting value for plot: "))
                plot_collatz_lengths(max_val)
            except ValueError:
                print("Please enter a valid integer.\n")

        elif choice == "9":
            toy_rsa_example()

        elif choice == "10":
            run_tests()

        else:
            print("Invalid option. Please choose 0-10.\n")


if __name__ == "__main__":
    main()