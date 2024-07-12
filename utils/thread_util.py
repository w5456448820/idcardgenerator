import math
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import List, Callable, Generator


def run_with_thread_pool(
        func: Callable,
        params: List = [],
        batch: int = 10
) -> Generator:
    tasks = []
    with ThreadPoolExecutor() as pool:
        # 数据切片大小
        n = int(math.ceil(len(params) / batch))
        print(f'data batch size: {batch}, data split size: {n}')

        for i in range(0, batch):
            spl = params[i*n:(i+1)*n]
            thread = pool.submit(func, spl)
            tasks.append(thread)

        for task in as_completed(tasks):
            yield task.result()