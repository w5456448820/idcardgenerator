from pdf2image import convert_from_path
import os

poppler_path = r'D:\soft\poppler-24.02.0\Library\bin'


def convert_pdf_to_images(pdf_path, output_folder, file_name):
    """
    将PDF文件转换为图片
    :param pdf_path: PDF文件的路径
    :param output_folder: 输出图片的文件夹路径
    """
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

        # 读取PDF文件并转换为图片
    images = convert_from_path(pdf_path, first_page=1, last_page=1, poppler_path=poppler_path)
    for i, image in enumerate(images):
        image.save(os.path.join(output_folder, f'{file_name}.png'), 'PNG')


def traverse_directory(directory, output_base_folder):
    """
    遍历目录及其子目录，转换所有PDF文件为图片
    :param directory: 要遍历的目录路径
    :param output_base_folder: 输出的基本文件夹路径
    """
    for root, dirs, files in os.walk(directory):
        for file in files:
            if file.endswith('.PDF'):
                pdf_path = os.path.join(root, file)
                # output_folder = os.path.join(output_base_folder, os.path.relpath(root, directory))
                # if not os.path.exists(output_folder):
                #     os.makedirs(output_folder)
                file_name = file.split("\\")[-1].split(".")[0]
                convert_pdf_to_images(pdf_path, output_base_folder, file_name)



if __name__ == "__main__":
    directory_to_scan = r'D:\项目\JK人才\源码和数据包\数据包\计算机视觉训练数据\专利PDF'  # 修改为你的PDF文件所在文件夹路径
    output_folder = r'D:\项目\JK人才\源码和数据包\数据包\计算机视觉训练数据\专利图片'  # 修改为你的输出文件夹路径
    traverse_directory(directory_to_scan, output_folder)