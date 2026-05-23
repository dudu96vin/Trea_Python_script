import re
import os
from datetime import datetime

SOURCE_FILE = r"西风碧树公众号文章合集260320前.md"
SAVE_FOLDER = r"分割"

os.makedirs(SAVE_FOLDER, exist_ok=True)

reg = re.compile(r"## (\d{4}-\d{2}-\d{2})\s+(.*?)(?=## \d{4}-\d{2}-\d{2}|$)", re.DOTALL)

def get_file_suffix(date_str: str) -> str:
    d = datetime.strptime(date_str, "%Y-%m-%d")
    year = d.year
    month = d.month
    if month <= 6:
        return f"{year}上半年"
    else:
        return f"{year}下半年"

try:
    with open(SOURCE_FILE, "r", encoding="utf-8") as f:
        all_text = f.read()
except FileNotFoundError:
    print("错误：未找到源文件，请核对文件名和路径！")
    exit()

content_dict = {}
match_list = reg.findall(all_text)

for date_txt, article_content in match_list:
    file_name_key = get_file_suffix(date_txt)
    full_block = f"## {date_txt} {article_content.strip()}\n\n"
    if file_name_key not in content_dict:
        content_dict[file_name_key] = []
    content_dict[file_name_key].append(full_block)

for half_name, article_list in content_dict.items():
    out_path = os.path.join(SAVE_FOLDER, f"{half_name}.md")
    with open(out_path, "w", encoding="utf-8") as fw:
        fw.writelines(article_list)
    print(f"已生成：{half_name}.md")

print("\n全部文章按【年份+上下半年】分割完成！")
print(f"保存目录：{SAVE_FOLDER}")