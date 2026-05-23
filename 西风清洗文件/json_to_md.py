import json

input_json = r"合并排序完成_微信公众号文章.json"
output_md = r"公众号文章合集.md"

with open(input_json, "r", encoding="utf-8") as f:
    data_list = json.load(f)

with open(output_md, "w", encoding="utf-8") as md_file:
    for item in data_list:
        update_time = item.get("update_time", "")
        title = item.get("title", "")
        content = item.get("content", "")
        
        md_file.write(f"## {update_time} {title}\n\n")
        md_file.write(f"{content}\n\n")

print("转换完成！")
print(f"文件已生成到：{output_md}")