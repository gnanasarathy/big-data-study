from mpi4py import MPI

comm = MPI.COMM_WORLD   # the "world" of all processes
rank = comm.Get_rank()  # which process am I?
size = comm.Get_size()  # how many total?

print(f"Hello from process {rank} of {size}")