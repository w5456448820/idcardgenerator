import math
from typing import List


def read_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.readlines()


def read_n_lines(filename, n):
    with open(filename, 'r', encoding='utf-8') as file:
        lines = []
        for i, line in enumerate(file):
            lines.append(line.strip())  # 去除行尾的换行符并添加到列表中
            if i >= n - 1:  # 当读取的行数达到n时停止
                break
        return lines

def data_split(data:List, batch: int):
    # print(f'每个进程处理的数据集大小为：{len(data)}')
    batch_size = len(data) // batch
    dataset = [data[i:i+batch_size] for i in range(0, len(data), batch_size)]
    # print(f'开启{len(dataset)}个协程，每个协程处理{batch_size}条数据')
    return dataset



