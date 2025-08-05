from mpi4py import MPI
import math
import time
start_time = time.time()
end_time = time.time()
def factorial(n):
    return math.factorial(n)

comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()

x = 1.0  # e^1 için
term = 10
local_result = 0.0
global_result = 0.0

# Sadece rank 0 işlemi yapar
if rank == 0:
    local_result = (x ** term) / factorial(term)

# Sonuçları toplar
global_result = comm.reduce(local_result, op=MPI.SUM, root=0)

if rank == 0:
    print(f"Taylor serisinin 99. terimi (Paralel): {global_result:.10f}")

print(f"Süre: {end_time - start_time} saniye")