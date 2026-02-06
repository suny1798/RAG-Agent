# 提供绝对路径

import os


def get_project_root() -> str:
    '''
    获取项目根目录的绝对路径
    '''

    # 获取当前文件路径
    current_file_path = os.path.abspath(__file__)

    # 获取文件所在文件夹的绝对路径
    current_dir_path = os.path.dirname(current_file_path)

    # 获取项目根目录的绝对路径
    return os.path.dirname(current_dir_path)


def get_abs_path(relative_path: str) -> str:
    '''
    传入相对路径，返回绝对路径
    '''

    project_root = get_project_root()
    return os.path.join(project_root, relative_path)

if __name__ == "__main__":
    print("项目根目录绝对路径：", get_project_root())
    print("相对路径 'data/file.txt' 的绝对路径：", get_abs_path('data/file.txt'))