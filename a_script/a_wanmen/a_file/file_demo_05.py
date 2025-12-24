"""
    桌面数据整理 (压缩处理 / 解压缩)
    操作: 先压缩, 再解压缩.

    测试前, 先删除以下路径的文件
    - ../../../b_resources/a_wanwen/a_file/demo05/demo05.zip
    - ../../../b_resources/a_wanwen/a_file/demo05/zip.txt
    - ../../../b_resources/a_wanwen/a_file/demo05/unzip/*
"""
import os
import zipfile


def zipf(_path):
    z = zipfile.ZipFile(os.path.join(_path, 'demo05.zip'), 'w')

    for file in os.listdir(os.path.join(_path, 'zipfolder')):
        z.write(os.path.join(_path, 'zipfolder', file), arcname=file)

        # 注意编码问题
        with open(os.path.join(_path, 'zip.txt'), 'a', encoding='gbk') as fw:
            fw.write(file + '\n')
    z.close()


def unzip(_path):
    z = zipfile.ZipFile(os.path.join(_path, 'demo05.zip'), 'r')
    for file in z.namelist():
        z.extract(file, os.path.join(_path, 'unzip'))


path = r"../../../b_resources/a_wanwen/a_file/demo05"
# zipf(path)
# unzip(path)
