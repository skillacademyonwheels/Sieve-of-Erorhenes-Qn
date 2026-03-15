### Generate prime numbes from 11 to 99 using sieve of Eratosthenes
def sieve_of_eratosthenes(n):
    prime = [True for i in range(n+1)]
    p = 2
    while (p * p <= n):
        if (prime[p] == True):
            for i in range(p * p, n+1, p):
                prime[i] = False
        p += 1
    prime_numbers = []
    for p in range(11, n):
        if prime[p]:
            prime_numbers.append(p)
    return prime_numbers

n = 99
prime_numbers = sieve_of_eratosthenes(n)
print(prime_numbers)