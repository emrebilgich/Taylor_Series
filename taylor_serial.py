import math
import time

start_time = time.time()
end_time = time.time()

# Faktöriyel hesaplayan fonksiyon
def factorial(n):
    return math.factorial(n)

# Taylor serisinin 99. terimini hesaplama
x = 1.0  # e^1 için
term = 10
result = (x ** term) / factorial(term)

print(f"Taylor serisinin 99. terimi: {result:.10f}")
print(f"Süre: {end_time - start_time} saniye")