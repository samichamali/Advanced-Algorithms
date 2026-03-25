import tracemalloc

# The help of AI was used to write this function, it's only used to record how much memory a function is using.

def evaluate_memory(func, *args):
    # start the tracing process (recording)
    tracemalloc.start()

    # Run function
    result = func(*args)

    # Get the maximum amount of memory used while the function was running
    current, peak = tracemalloc.get_traced_memory()

    # End the tracing process
    tracemalloc.stop()

    # Just prints the memory usage in Megabytes for the user to know.
    print(f"Algorithm: {func.__name__}")
    print(f"Current memory usage: {current / 10 ** 6:.4f} MB")
    print(f"Peak memory usage: {peak / 10 ** 6:.4f} MB")
    return result
