#using concept
'''1.Decorator 2.Context Manager'''


#Task Profile and Data Processor       
import time
import logging
from contextlib import contextmanager
from dataclasses import dataclass
from typing import Generator, List, Callable

# Setup logging
logging.basicConfig(level=logging.INFO, format='[%(levelname)s] %(message)s')

# Context manager for timing
@contextmanager
def timer(task_name: str):
    start = time.perf_counter()
    yield
    elapsed = time.perf_counter() - start
    logging.info(f"Task '{task_name}' completed in {elapsed:.3f}s")

# Decorator for profiling functions
def profile(func: Callable) -> Callable:
    def wrapper(*args, **kwargs):
        logging.info(f"Running {func.__name__}()")
        start = time.perf_counter()
        result = func(*args, **kwargs)
        logging.info(f"{func.__name__}() took {time.perf_counter() - start:.3f}s")
        return result
    return wrapper

@dataclass
class DataPoint:
    value: float
    timestamp: float = time.time()

class DataProcessor:
    def __init__(self, data: List[DataPoint]):
        self.data = data

    @profile
    def normalize(self) -> None:
        values = [d.value for d in self.data]
        min_v, max_v = min(values), max(values)
        for d in self.data:
            d.value = (d.value - min_v) / (max_v - min_v + 1e-9)

    def filtered(self, threshold: float) -> Generator[DataPoint, None, None]:
        for d in self.data:
            if d.value > threshold:
                yield d

if __name__ == "__main__":
    import random
    data = [DataPoint(random.uniform(10, 100)) for _ in range(10)]

    with timer("Normalization and Filtering"):
        processor = DataProcessor(data)
        processor.normalize()
        high_values = list(processor.filtered(0.5))
        logging.info(f"Filtered {len(high_values)} points > 0.5")


print("Gopi Prajapati")

