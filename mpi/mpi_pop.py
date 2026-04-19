from mpi4py import MPI

comm = MPI.COMM_WORLD
rank = comm.Get_rank()

if rank == 0:
    data = {"key": "value", "from": "process-0"}
    comm.send(data, dest=1)   # send to rank 1
    print("Rank 0: sent data to rank 1")

elif rank == 1:
    data = comm.recv(source=0) # wait for rank 0
    print(f"Rank 1: received → {data}")

elif rank == 2:
    print(f"Hey i am rank {rank} and i am doing nothing")