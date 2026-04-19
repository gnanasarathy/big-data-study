from mpi4py import MPI
import numpy as np

comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()

print(f"Rank {rank} of {size} is starting...")

# Root creates full data
if rank == 0:
    data = np.arange(1, size * 4 + 1, dtype='i')  # [1..16]
else:
    data = None

# 🔥 Broadcast: everyone gets the SAME full data
data = comm.bcast(data, root=0)

# Each process manually picks its chunk
chunk_size = 4
start = rank * chunk_size
end = start + chunk_size

print(f"Rank {rank}: full data = {data}")
chunk = data[start:end]

local_sum = np.sum(chunk)
print(f"Rank {rank}: got {chunk}, local_sum={local_sum}")

# Reduce (same as before)
total = comm.reduce(local_sum, op=MPI.SUM, root=0)

if rank == 0:
    print(f"\nTotal sum (all ranks): {total}")