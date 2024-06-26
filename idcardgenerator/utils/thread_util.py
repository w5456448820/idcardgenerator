import math
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import List, Callable, Generator


def run_with_thread_pool(
        func: Callable,
        params: List = []
) -> Generator:
    tasks = []
    with ThreadPoolExecutor() as pool:
        # 数据切片大小
        n = int(math.ceil(len(params) / 100))

        for i in range(0, 101):
            spl = params[n*i:(i+1)*n]
            thread = pool.submit(func, spl)
            tasks.append(thread)

        for task in as_completed(tasks):
            yield task.result()