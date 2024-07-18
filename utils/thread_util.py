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
        print(f'Data batches: {batch}, Data batch size: {n}')

        for i in range(0, batch):
            start = i * n
            end = min((i + 1) * n, len(params))  # 防止索引越界
            spl = params[start:end]
            thread = pool.submit(func, spl)
            tasks.append(thread)

        # 等待所有任务完成并获取结果
        for task in as_completed(tasks):
            try:
                yield task.result()
            except Exception as e:
                print(f"An error occurred: {e}")