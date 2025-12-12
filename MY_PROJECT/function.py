import shutil
import os

def copy_func(source_dir, des_dir):
    list_name = os.listdir(source_dir)
    for file_name in list_name:
        shutil.copy(os.path.join(source_dir, file_name), os.path.join(des_dir, file_name))


source_dir = "source_dir"
des_dir = "des_dir"

copy_func(source_dir, des_dir)