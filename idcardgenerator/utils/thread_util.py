
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import List, Callable, Generator


def run_with_thread_pool(
        func: Callable,
        params: List = []
) -> Generator:
    tasks = []
    with ThreadPoolExecutor() as pool:
        for arg in params:
            thread = pool.submit(func, arg)
            tasks.append(thread)

        for task in as_completed(tasks):
            yield task.result()