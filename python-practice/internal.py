def simulate():
    print("Internal Fragmentation Simulation")

    size = 4096
    request = 3000

    print(f"Page size: {size}")
    print(f"Request size: {request}")

    allocated_pages = (request + size - 1) // size
    allocated_memory = allocated_pages * size
    internal_fragmentation = allocated_memory - request

    print(f"Allocated pages: {allocated_pages}")
    print(f"Internal fragmentation/ wasted space: {internal_fragmentation}")
    
simulate()
