def prime_factors(n):
    factors = []
    divisor = 2
    while n > 1:
        while n % divisor == 0:  
            factors.append(divisor)
            n //= divisor
        divisor += 1
    return factors


print(prime_factors(84))   
print(prime_factors(100))  