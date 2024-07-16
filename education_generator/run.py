import sys
sys.path.append("..")
from utils.annotate_util import measure_time
from edu_gen import create_card, to_card_data
from utils.file_util import read_file, read_n_lines
from utils.thread_util import run_with_thread_pool

# data = [['张无忌','男','计算机','1990-3-24','河北外国语学院','张三丰','本科','5215190395828234808','1990-3-24','2024-3-24','1990-3-24','12306','00d4a7b0-6243-4643-b379-d70e0b9a26b2.png']]

file = r'D:\项目\JK人才\数据\学历学位证\byzinfo.csv'

"""
# 生成图片
"""
@measure_time
def cc():
    source = read_file(file)
    # source = read_n_lines(file, 5)
    create_card(source)

@measure_time
def create_card_multithread():
    # 读取数据
    source = read_file(file)
    # source = read_n_lines(file, 5)
    print(f'数据准备完成，数据量:{len(source)}')
    for result in run_with_thread_pool(create_card, source, 5):
        print(result)

if __name__ == '__main__':
    # cc()
    create_card_multithread()