from mpi4py import MPI
import numpy as np

comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()
print(f"Rank {rank} of {size} is starting...")

# Root (rank 0) has the full data
if rank == 0:
    data = np.arange(1, size * 4 + 1, dtype='i')  # [1..16]
else:
    data = None

# Split data equally, one chunk per process
chunk = np.empty(4, dtype='i')
comm.Scatter(data, chunk, root=0)  # UPPER = numpy arrays

local_sum = np.sum(chunk)
print(f"Rank {rank}: got {chunk}, local_sum={local_sum}")

# Each process sends its sum back to root
total = comm.reduce(local_sum, op=MPI.SUM, root=0)

if rank == 0:
    print(f"\nTotal sum (all ranks): {total}")