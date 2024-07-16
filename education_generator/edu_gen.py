from typing import List

from Education import Education
import os
import PIL.Image as PImage
from PIL import ImageFont, ImageDraw
import cv2
import numpy as np
from utils.common_util import create_dir,now_date
from utils.annotate_util import measure_time
from utils.thread_util import run_with_thread_pool

base_dir = os.path.join(os.path.dirname(__file__), 'template')
output_path = os.path.join(os.path.dirname('__file__'), 'output')
yinz_dir = r'D:\项目\JK人才\数据\学历学位证\学位印章'

create_dir(output_path)

def create_card(source):
    cards = to_card_data(source)
    for c in cards:
        try:
            generator(c)
        except Exception as e:
            print(f'生成卡片出错了，原因可能是：{e}')

def to_card_data(data):
    cards = []
    for s in data:
        d = s.replace("\"",'').split(",")
        print(d)
        try:
            card = Education()
            card.name = d[0].replace("\u3000",' ') if "\u3000" in d[0] else d[0]
            card.sex = d[1]
            card.major = d[2]
            birth = [] if d[3] is None else d[3].split('-')
            card.birth_year = birth[0]
            card.birth_mon = birth[1]
            card.birth_day = birth[2]
            card.college_name = d[4]
            card.principal = d[5]
            card.degree = d[6]
            card.number = d[7]
            card_study_start = [] if d[8] is None else d[8].split('-')
            card_study_end = [] if d[9] is None else d[9].split('-')
            card.study_start_year = card_study_start[0]
            card.study_start_mon = card_study_start[1]
            card.study_end_year = card_study_end[0]
            card.study_end_mon = card_study_end[1]
            card_date = [] if d[10] is None else d[10].split('-')
            card.year = card_date[0]
            card.mon = card_date[1]
            card.day = card_date[2]
            card.id = d[11]
            card.yinz = d[12]
            cards.append(card)
        except Exception as e:
            print(f'从原始数据构造证件出错了，原因可能是：{e}')
    return cards


"""
毕业证生成
"""
@measure_time
def generator(e: Education):
    # 模板
    im = PImage.open(os.path.join(base_dir, 'byz.png'))

    # 印章
    yinz = os.path.join(yinz_dir, e.yinz)
    avatar = PImage.open(yinz)  # 500x670

    name_font = ImageFont.truetype(os.path.join(base_dir, 'STKAITI.tff'), 28)
    other_font = ImageFont.truetype(os.path.join(base_dir, 'STKAITI.tff'), 28)
    bdate_font = ImageFont.truetype(os.path.join(base_dir, 'STKAITI.tff'), 28)
    id_font = ImageFont.truetype(os.path.join(base_dir, 'ocrb10bt.ttf'), 28)
    fzskt_font = ImageFont.truetype(os.path.join(base_dir, 'FZSTK.ttf'), 55)
    simsun_font = ImageFont.truetype(os.path.join(base_dir, 'simsun.ttc'), 55)
    stkaiti_font = ImageFont.truetype(os.path.join(base_dir, 'STKAITI.tff'), 55)
    qm_font = ImageFont.truetype(os.path.join(base_dir, 'STXINGKA.ttf'), 50)


    draw = ImageDraw.Draw(im)
    draw.text((173, 290), e.name, fill=(0, 0, 0), font=name_font)
    draw.text((335, 290), e.sex, fill=(0, 0, 0), font=other_font)
    draw.text((410, 290), e.birth_year, fill=(0, 0, 0), font=bdate_font)
    draw.text((530, 290), e.birth_mon, fill=(0, 0, 0), font=bdate_font)
    draw.text((620, 290), e.birth_day, fill=(0, 0, 0), font=bdate_font)
    draw.text((790, 290), e.study_start_year, fill=(0, 0, 0), font=bdate_font)
    draw.text((905, 290), e.study_start_mon, fill=(0, 0, 0), font=bdate_font)
    draw.text((120, 340), e.study_end_year, fill=(0, 0, 0), font=bdate_font)
    draw.text((240, 340), e.study_end_mon, fill=(0, 0, 0), font=bdate_font)
    draw.text((390, 340), e.major, fill=(0, 0, 0), font=other_font)
    draw.text((100, 390), e.degree, fill=(0, 0, 0), font=other_font)
    draw.text((280, 520), e.college_name, fill=(0, 0, 0), font=other_font)

    draw.text((741, 512), e.principal, fill=(0, 191, 255), font=qm_font)

    draw.text((182, 621), e.number, fill=(0, 0, 0), font=id_font)
    draw.text((710, 611), e.year, fill=(0, 0, 0), font=bdate_font)
    draw.text((815, 611), e.mon, fill=(0, 0, 0), font=bdate_font)
    draw.text((880, 611), e.day, fill=(0, 0, 0), font=bdate_font)

    # 自动抠图
    avatar = cv2.cvtColor(np.asarray(avatar), cv2.COLOR_RGBA2BGRA)
    im = cv2.cvtColor(np.asarray(im), cv2.COLOR_RGBA2BGRA)

    im = change_background(avatar, im, (200, 200), (440, 300))
    im = PImage.fromarray(cv2.cvtColor(im, cv2.COLOR_BGRA2RGBA))

    img_name = str(now_date()) + '_' + e.id + '_' + 'color_byz.png'
    save_path = os.path.join(output_path, img_name)
    im.save(save_path)
    print('图片已生成: ', img_name)


def change_background(img, img_back, zoom_size, center):
    # 缩放
    img = cv2.resize(img, zoom_size)
    rows, cols, channels = img.shape

    # 转换hsv
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    diff = [5, 30, 30]
    gb = hsv[0, 0]
    lower_blue = np.array(gb - diff)
    upper_blue = np.array(gb + diff)
    mask = cv2.inRange(hsv, lower_blue, upper_blue)

    # 腐蚀膨胀
    erode = cv2.erode(mask, None, iterations=1)
    dilate = cv2.dilate(erode, None, iterations=1)

    # 粘贴
    for i in range(rows):
        for j in range(cols):
            if dilate[i, j] == 0:  # 0代表黑色的点
                center_j = center[0] + i, center[1] + j
                img_back[center_j] = img[i, j]  # 此处替换颜色，为BGR通道

    return img_back
