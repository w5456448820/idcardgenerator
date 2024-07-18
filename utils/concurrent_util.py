from concurrent.futures import ProcessPoolExecutor
from typing import Callable, List
import math
import multiprocessing as mp


def run_with_process_pool(
        func: Callable,
        params: List,
        batch: int = 10
) -> List:
    results = []
    with ProcessPoolExecutor() as pool:
        # 数据切片大小
        n = int(math.ceil(len(params) / batch))
        print(f'Data batches: {batch}, Data batch size: {n}')

        # 提交任务到进程池
        futures = []
        for i in range(batch):
            start = i * n
            end = min((i + 1) * n, len(params))
            spl = params[start:end]
            future = pool.submit(func, spl)
            futures.append(future)

            # 等待所有任务完成并收集结果
        for future in futures:
            try:
                result = future.result()
                if isinstance(result, list):
                    results.extend(result)
                else:
                    results.append(result)
            except Exception as e:
                print(f"An error occurred in a process: {e}")

    return results


# 使用多进程运行 async_run
def run_with_process_pool_v2(func, source, num_processes):
    with mp.Pool(num_processes) as pool:
        # 分割数据到多个部分，每部分在一个进程中处理
        # 这里source可以被均匀分割且每个部分可以独立处理
        chunk_size = len(source) // num_processes  # 向下取整
        chunks = [source[i:i+chunk_size] for i in range(0, len(source), chunk_size)]
        pool.map(func, chunks)

