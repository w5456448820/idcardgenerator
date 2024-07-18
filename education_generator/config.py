import os
from utils.common_util import create_dir

file = r'D:\项目\JK人才\数据\学历学位证\byzinfo.csv'
yinz_dir = r'D:\项目\JK人才\数据\学历学位证\学位印章'
output_path = os.path.join(os.path.dirname('__file__'), 'output')

create_dir(output_path)