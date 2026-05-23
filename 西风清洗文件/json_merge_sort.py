import json

file1 = r"记忆承载 微信公众号文章2 清洗1.json"
file2 = r"记忆承载3 微信公众号文章2 清洗.json"

def load_json(filename):
    with open(filename, "r", encoding="utf-8") as f:
        return json.load(f)

try:
    data1 = load_json(file1)
    data2 = load_json(file2)
    print(f"文件1 读取成功，共 {len(data1)} 条数据")
    print(f"文件2 读取成功，共 {len(data2)} 条数据")
except Exception as e:
    print(f"读取文件失败：{e}")
    exit()

merged_data = data1 + data2

sorted_data = sorted(
    merged_data,
    key=lambda x: (
        x["update_time"],
        0 if x in data1 else 1
    )
)

output_file = r"合并排序完成_微信公众号文章.json"
with open(output_file, "w", encoding="utf-8") as f:
    json.dump(sorted_data, f, ensure_ascii=False, indent=4)

print(f"\n合并完成！")
print(f"总数据量：{len(sorted_data)} 条")
print(f"输出文件：{output_file}")