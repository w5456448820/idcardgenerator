import sys
sys.path.append("..")
from utils.annotate_util import measure_time
from edu_gen import create_card, to_card_data



data = [['张无忌','男','计算机','1990-3-24','河北外国语学院','张三丰','本科','5215190395828234808','1990-3-24','2024-3-24','1990-3-24','12306']]


"""
# 生成图片
"""
@measure_time
def cc():
    create_card(to_card_data(data))

if __name__ == '__main__':
    cc()