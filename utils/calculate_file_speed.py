import os
from time import time


async def calculate_file_generation_speed(folder_path, start_time):
    # 获取文件夹中文件的数量
    files_before = len(os.listdir(folder_path))

    # 再次获取文件夹中文件的数量
    files_after = len(os.listdir(folder_path))

    # 记录结束时间
    end_time = time()

    # 计算生成速度（文件数/时间（秒））
    generation_speed = (files_after - files_before) / (end_time - start_time)
    return generation_speed


async def speed(folder_path, start_time):
    while True:
        speed = calculate_file_generation_speed(folder_path, start_time)
        print(f'每秒生成文件数:{speed} 个/second')
        time.sleep(10)