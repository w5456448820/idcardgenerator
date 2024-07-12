from setuptools import setup

setup(name='idcard_generator',
      version='0.0.2',
      description='idcard_generator',
      url='https://github.com/airob0t/idcardgenerator',
      author='airobot',
      author_email='airobot@airobot.link',
      license='GPL-3.0',
      packages=['idcard_generator'],
      # data_files=['idcard_generator/usedres/empty.png', 'idcard_generator/usedres/fzhei.ttf', 'idcard_generator/usedres/hei.ttf', 'idcard_generator/usedres/ico.icns', 'idcard_generator/usedres/ocrb10bt.ttf'],
      include_package_data=True,
      install_requires=['numpy', 'pillow', 'opencv-python']
      )
