# 文件的编写
# with open('study/day06/test0.txt', 'w', encoding='utf-8') as f:
#     f.write('Hello, World!\n')

# 同时读写
# with open('study/day06/test0.txt', 'r+', encoding='utf-8') as f:
#     content = f.read()
#     print(content)
#     f.write('This is a new line.\n')

# 追加模式（用 __file__ 定位同目录文件，避免受运行目录影响）
from pathlib import Path

file_path = Path(__file__).resolve().parent / 'test0.txt'
with open(file_path, 'a', encoding='utf-8') as f:
    f.write('This line is appended.\n')