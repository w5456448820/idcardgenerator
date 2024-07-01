from card import Card
import os
import PIL.Image as PImage
from PIL import ImageFont, ImageDraw
import cv2
import numpy as np
import uuid
from utils.common_util import create_dir,now_date
from utils.annotate_util import measure_time
from utils.thread_util import run_with_thread_pool
from database import get_data_from_db

base_dir = os.path.join(os.path.dirname(__file__), 'usedres')
output_path = os.path.join(os.path.dirname('__file__'), 'output')

create_dir(output_path)


def create_card_multithread(data):
    # 分批读取数据
    if not data:
        data = get_data_from_db()

    print(f'数据准备完成，数据量:{len(data)}')
    cards = card_data(data)
    for result in run_with_thread_pool(create_card, cards, 100):
        print(result)

def create_card(data):
    for c in data:
        try:
            generator(c)
        except Exception as e:
            print(f'生成身份证卡片出错了，原因可能是：{e}')
"""
 构造身份证卡片
"""
def card_data(ic_data):
    cards = []
    for d in ic_data:
        try:
            card = Card()
            card.name = d[0].replace("\u3000",' ') if "\u3000" in d[0] else d[0]
            card.sex = d[1]
            card.nation = d[2]
            birth = [] if d[3] is None else d[3].split('-')
            card.year = birth[0]
            card.mon = birth[1]
            if birth[2] is not None and '00:00:00' in birth[2]:
                card.day = birth[2].replace('00:00:00', '').strip()
            else:
                card.day = birth[2].strip()
            card.addr = d[4]
            card.idn = d[5]
            card.org = d[6]
            card.life = d[7]
            card.id = d[8]
            cards.append(card)
        except Exception as e:
            print(f'从原始数据构造身份证出错了，原因可能是：{e}')
    return cards

@measure_time
def generator(c: Card):
    # 模板
    im = PImage.open(os.path.join(base_dir, 'empty.png'))
    # 头像
    avatar_path = os.path.join(base_dir, 'ico.ico')
    avatar = PImage.open(avatar_path)  # 500x670

    name_font = ImageFont.truetype(os.path.join(base_dir, 'hei.ttf'), 72)
    other_font = ImageFont.truetype(os.path.join(base_dir, 'hei.ttf'), 60)
    bdate_font = ImageFont.truetype(os.path.join(base_dir, 'fzhei.ttf'), 60)
    id_font = ImageFont.truetype(os.path.join(base_dir, 'ocrb10bt.ttf'), 72)

    draw = ImageDraw.Draw(im)
    draw.text((630, 690), c.name, fill=(0, 0, 0), font=name_font)
    draw.text((630, 840), c.sex, fill=(0, 0, 0), font=other_font)
    draw.text((1030, 840), c.nation, fill=(0, 0, 0), font=other_font)
    draw.text((630, 980), c.year, fill=(0, 0, 0), font=bdate_font)
    draw.text((950, 980), c.mon, fill=(0, 0, 0), font=bdate_font)
    draw.text((1150, 980), c.day, fill=(0, 0, 0), font=bdate_font)
    start = 0
    loc = 1120
    while start + 11 < len(c.addr):
        draw.text((630, loc), c.addr[start:start + 11], fill=(0, 0, 0), font=other_font)
        start += 11
        loc += 100

    draw.text((630, loc), c.addr[start:], fill=(0, 0, 0), font=other_font)
    draw.text((950, 1475), c.idn, fill=(0, 0, 0), font=id_font)
    draw.text((1050, 2750), c.org, fill=(0, 0, 0), font=other_font)
    draw.text((1050, 2895), c.life, fill=(0, 0, 0), font=other_font)

    # 自动抠图
    avatar = cv2.cvtColor(np.asarray(avatar), cv2.COLOR_RGBA2BGRA)
    im = cv2.cvtColor(np.asarray(im), cv2.COLOR_RGBA2BGRA)
    im = changeBackground(avatar, im, (500, 670), (690, 1500))
    im = PImage.fromarray(cv2.cvtColor(im, cv2.COLOR_BGRA2RGBA))

    img_name = str(now_date()) + '_' + c.id + '_' + 'color.png'
    save_path = os.path.join(output_path, img_name)
    im.save(save_path)
    print('图片已生成: ', img_name)

def changeBackground(img, img_back, zoom_size, center):
    # 缩放
    img = cv2.resize(img, zoom_size)
    rows, cols, channels = img.shape

    # 转换hsv
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    # 获取mask
    #lower_blue = np.array([78, 43, 46])
    #upper_blue = np.array([110, 255, 255])
    diff = [5, 30, 30]
    gb = hsv[0, 0]
    lower_blue = np.array(gb - diff)
    upper_blue = np.array(gb + diff)
    mask = cv2.inRange(hsv, lower_blue, upper_blue)
    # cv2.imshow('Mask', mask)

    # 腐蚀膨胀
    erode = cv2.erode(mask, None, iterations=1)
    dilate = cv2.dilate(erode, None, iterations=1)

    # 粘贴
    for i in range(rows):
        for j in range(cols):
            if dilate[i, j] == 0:  # 0代表黑色的点
                img_back[center[0] + i, center[1] + j] = img[i, j]  # 此处替换颜色，为BGR通道

    return img_back




