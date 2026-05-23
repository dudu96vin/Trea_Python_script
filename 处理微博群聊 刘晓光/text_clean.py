import re

def clean_text():
    input_path = "0521-0710-0521-1150.txt"
    output_path = "0521-0710-0521-1150_clean.txt"
    
    with open(input_path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    
    result = []
    via_flag = False
    via_name = None
    boss_flag = False

    for line in lines:
        line_stripped = line.strip()
        
        if "biaotai" in line_stripped:
            continue
        
        if re.fullmatch(r'[·\s]*', line_stripped):
            continue

        if line_stripped.endswith("真爱粉"):
            via_flag = True
            via_name = line_stripped.replace("真爱粉", "")
            continue
        
        if "刘晓光Savvy群主" in line_stripped:
            boss_flag = True
            continue

        if via_flag:
            if line_stripped.startswith('·'):
                content = re.sub(r'^·+\s*', '', line_stripped)
            else:
                content = line_stripped
            if content == "「微博」":
                via_flag = False
                via_name = None
                continue
            result.append(f"{via_name}：{content}")
            via_flag = False
            via_name = None
            continue
        
        if boss_flag:
            if line_stripped.startswith('·'):
                content = re.sub(r'^·+\s*', '', line_stripped)
            else:
                content = line_stripped
            result.append(f"群主 刘晓光：{content}")
            boss_flag = False
            continue
        
        if line_stripped.endswith("加入了群"):
            continue
        
        if re.match(r'^恭喜.*升级至', line_stripped):
            continue
        
        if re.match(r'^恭喜.*标识', line_stripped):
            continue
        
        if "今日获得" in line_stripped and "标识" in line_stripped:
            continue
        
        if "我发布了新微博，快来围观吧！" in line_stripped:
            continue
        
        if "涉及资金问题请务必提高警惕" in line_stripped:
            continue
        
        if line_stripped == "「微博」" or line_stripped == "via：「微博」":
            continue
        
        has_time_info = re.search(r'(0\d-\d{2}|星期日|星期六|星期五|星期四|星期三|星期二|星期一)', line_stripped)
        if has_time_info and line_stripped.startswith('·'):
            cleaned_line = line_stripped[has_time_info.start():]
            result.append(cleaned_line)
            continue
        
        if line_stripped.startswith('·'):
            cleaned_line = re.sub(r'^·+\s*', '', line_stripped)
            if cleaned_line:
                result.append(cleaned_line)
            continue
        
        if line_stripped:
            result.append(line_stripped)

    content = '\n\n'.join(result)
    
    content = re.sub(r'\n\n- - - - - - - - - - - - - - -\n\n', '\n- - - - - - - - - - - - - - -\n', content)
    
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content + '\n')

    print("清洗完成！结果已保存至 0521-0710-0521-1150_clean.txt")

if __name__ == "__main__":
    clean_text()
