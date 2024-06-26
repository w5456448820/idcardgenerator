
import os

def now_date():
    from datetime import datetime
    now = datetime.now()
    today = now.date()
    return today


def create_dir(output_path):
    # 创建一个文件夹
    os.makedirs(output_path, exist_ok=True)