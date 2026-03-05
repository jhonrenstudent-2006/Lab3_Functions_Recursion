def monitor(func):
    """Decorator to print processing status."""
    def wrapper(*args, **kwargs):
        print("Processing Started")
        result = list(func(*args, **kwargs))
        print("Processing Completed")
        return result
    return wrapper

@monitor
def play_count_stream(limit):
    """Generator yielding squared even numbers up to the limit."""
    for i in range(limit + 1):
        if i % 2 == 0:
            yield i ** 2