

def findRepeatingPeriod(a,N):
    """
    Finds the smallest positive integer r such that a^r ≡ 1 (mod N).
    This is used in Shor's algorithm to find the period of a function.
    """
    r = 1
    while True:
        if pow(a, r, N) == 1:
            return r
        r += 1

def gcd(a, b):
    """
    Computes the greatest common divisor of a and b using the Euclidean algorithm.
    """
    while b:
        a, b = b, a % b
    return a

def main():
    print("What number do you want to factor?")
    N = int(input())

    for a in range(2, N):
        g = gcd(a, N)

        # If gcd != 1, we found a factor trivially!
        if g != 1:
            print(f"Found trivial factor: {g} divides {N}")
            print(f"{N} = {g} × {N // g}")
            return

        # gcd = 1, so we can use Shor's algorithm
        print(f"Trying a = {a} (coprime to {N})")
        period = findRepeatingPeriod(a, N)
        print(f"Period r = {period}")

        # Period must be even for Shor's to work
        if period % 2 != 0:
            print(f"Period is odd, trying next a...")
            continue

        # Calculate potential factors
        x = int(pow(a, period // 2, N))  # Use integer division

        factor1 = gcd(x - 1, N)
        factor2 = gcd(x + 1, N)

        print(f"x = {a}^{period//2} mod {N} = {x}")
        print(f"gcd({x}-1, {N}) = {factor1}")
        print(f"gcd({x}+1, {N}) = {factor2}")

        if factor1 != 1 and factor1 != N:
            print(f"\nSuccess! {N} = {factor1} × {N // factor1}")
            return
        if factor2 != 1 and factor2 != N:
            print(f"\nSuccess! {N} = {factor2} × {N // factor2}")
            return

        print("No factors found with this a, trying next...\n")



if __name__ == "__main__":
    main()