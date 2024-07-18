import sys
sys.path.append("..")
from utils.annotate_util import measure_time
from edu_gen import create_card
from utils.file_util import read_file, read_n_lines, data_split
from utils.thread_util import run_with_thread_pool
from utils.concurrent_util import run_with_process_pool,run_with_process_pool_v2
from config import file, output_path
import time
import asyncio
import os
import multiprocessing as mp
from async_edu_gen import work

# source = [['张无忌','男','计算机','1990-3-24','河北外国语学院','张三丰','本科','5215190395828234808','1990-3-24','2024-3-24','1990-3-24','12306','00d4a7b0-6243-4643-b379-d70e0b9a26b2.png']]



"""
# 功能测试方法
"""
@measure_time
def cc():
    source = read_n_lines(file, 5)
    create_card(source)


"""
并发执行:多线程
"""
@measure_time
def run_multithread():
    # 读取数据
    # source = read_file(file)
    source = read_n_lines(file, 100)
    print(f'数据准备完成，数据量:{len(source)}')
    cpu_cors = mp.cpu_count()

    print(f'CPU Cores:{cpu_cors}, 开启线程数：{2*cpu_cors}')
    for result in run_with_thread_pool(create_card, source, 2*cpu_cors):
        print(result)


"""
并发执行:多进程
"""
@measure_time
def run_multiprocess():
    # 读取数据
    # source = read_file(file)
    source = read_n_lines(file, 2000)
    print(f'数据准备完成，数据量:{len(source)}')
    cpu_cors = mp.cpu_count()

    print(f'CPU Cores:{cpu_cors}, 开启进程数：{cpu_cors}')
    run_with_process_pool(create_card, source, cpu_cors)


"""
并行协程任务
"""
async def coroutine_tasks(source):
    tasks = [work(d) for d in data_split(source, 8)]
    await asyncio.gather(*tasks)


"""
使用异步执行work任务
"""
def run_async(source):
    asyncio.run(coroutine_tasks(source))

"""
使用多进程执行每个异步任务
"""
@measure_time
def run_multiprocess_async():
    # 读取数据
    source = read_file(file)
    # source = read_n_lines(file, 2000)
    print(f'数据准备完成，数据量:{len(source)}')
    cpu_cors = mp.cpu_count()

    print(f'CPU Cores:{cpu_cors}, 开启进程数：{cpu_cors}')
    run_with_process_pool_v2(run_async, source, cpu_cors)

if __name__ == '__main__':
    # cc()
    # run_multithread()
    # run_multiprocess()
    run_multiprocess_async()