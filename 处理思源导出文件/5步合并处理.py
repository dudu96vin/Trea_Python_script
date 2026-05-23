import os
import re
import shutil

SOURCE_FOLDER = r"D:\ChatFile\test\p1\处理思源导出文件\dell"
OUTPUT_FOLDER = r"D:\ChatFile\test\p1\处理思源导出文件\EEll"

def clean_weibo_content(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()

        lines_to_remove = [
            '返回', '公开', '已编辑', '发布于', '来自', '同时转发', '按热度', '按时间',
            '已加载全部评论', '正在加载', '当前时间', '时长', '加载完成',
            '复制视频地址', '正在小窗播放中', '点击展开',
            '赞赏金额', '次观看', '公益赞赏', '已过滤部分评论',
            '最新微博', '全部关注', '好友圈',
            '我居然有打赏功能了，开心', '为TA助威', '点赞是美意，赞赏是鼓励', '解锁真爱粉徽章',
            '觉得本文对你有用，请打赏', '博主已开启防火墙，部分内容暂不展示'
        ]
        for text in lines_to_remove:
            pattern = re.compile(r'^\s*' + text + r'.*?\s*$', re.MULTILINE)
            content = pattern.sub('', content)

        content = re.sub(r'^.*请谨慎评论.*\n?', '', content, flags=re.MULTILINE)

        content = re.sub(r'^!\[.*?\]\(.*?\)$', '', content, flags=re.MULTILINE)
        content = re.sub(r'<video.*?</video>', '', content, flags=re.DOTALL | re.MULTILINE)
        content = re.sub(r'\n{3,}', '\n\n', content)

        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        return True
    except Exception as e:
        print(f"清理文件 {file_path} 失败: {e}")
        return False

def remove_navigation(content):
    pattern_nav = r'##\s*首页[\s\S]*?(?=\[.*?\]\(https?://weibo\.com/u/\d+\))'
    return re.sub(pattern_nav, '', content, flags=re.MULTILINE)

def remove_blogger_info(content):
    pattern = r'\n\n\d{3,5}\n\n关注\n\n.*'
    return re.sub(pattern, '', content, flags=re.DOTALL)

def clean_navigation_and_blogger(folder_path):
    if not os.path.exists(folder_path):
        return
    count_nav = 0
    count_blogger = 0
    for root, dirs, files in os.walk(folder_path):
        for file in files:
            if file.endswith('.md'):
                file_path = os.path.join(root, file)
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                    original_content = content

                    content = remove_navigation(content)
                    if content != original_content:
                        count_nav += 1

                    original_content = content
                    content = remove_blogger_info(content)
                    if content != original_content:
                        count_blogger += 1

                    if content != original_content:
                        with open(file_path, 'w', encoding='utf-8') as f:
                            f.write(content)
                except Exception as e:
                    print(f"清理失败 {file_path}: {e}")
    return count_nav, count_blogger

def batch_clean(folder_path):
    if not os.path.exists(folder_path):
        print(f"错误：清理路径 '{folder_path}' 不存在！")
        return
    for root, dirs, files in os.walk(folder_path):
        for file in files:
            if file.endswith('.md'):
                file_path = os.path.join(root, file)
                if clean_weibo_content(file_path):
                    print(f"已清理: {file_path}")

def batch_rename_md_files(folder_path):
    if not os.path.exists(folder_path):
        print(f"错误：重命名路径 '{folder_path}' 不存在！")
        return

    no_timestamp_folder = os.path.join(folder_path, "未找到时间戳")
    if not os.path.exists(no_timestamp_folder):
        os.makedirs(no_timestamp_folder)
        print(f"创建文件夹：{no_timestamp_folder}")

    pattern = r'\[(\d{2}-\d{1,2}-\d{1,2} \d{1,2}:\d{2})\]'

    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)
        if os.path.isdir(file_path):
            continue
        if filename.lower().endswith('.md'):
            try:
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                except UnicodeDecodeError:
                    with open(file_path, 'r', encoding='gbk') as f:
                        content = f.read()

                match = re.search(pattern, content)
                if match:
                    timestamp = match.group(1).replace(':', '-')
                    new_filename = f"{timestamp}_{filename}"
                    new_file_path = os.path.join(folder_path, new_filename)

                    if os.path.exists(new_file_path):
                        name, ext = os.path.splitext(filename)
                        count = 1
                        while os.path.exists(os.path.join(folder_path, f"{timestamp}_{name}_{count}{ext}")):
                            count += 1
                        new_filename = f"{timestamp}_{name}_{count}{ext}"
                        new_file_path = os.path.join(folder_path, new_filename)

                    os.rename(file_path, new_file_path)
                    print(f"已重命名：{filename} -> {new_filename}")
                else:
                    target_path = os.path.join(no_timestamp_folder, filename)
                    if os.path.exists(target_path):
                        name, ext = os.path.splitext(filename)
                        count = 1
                        while os.path.exists(os.path.join(no_timestamp_folder, f"{name}_{count}{ext}")):
                            count += 1
                        target_path = os.path.join(no_timestamp_folder, f"{name}_{count}{ext}")
                    shutil.move(file_path, target_path)
                    print(f"提示：{filename} 未找到时间戳，已移动到「未找到时间戳」文件夹")

            except PermissionError:
                print(f"错误：无权限访问 {filename}")
            except Exception as e:
                print(f"处理 {filename} 异常: {e}")

def get_blogger_name(file_path):
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()

        time_pattern = r'\[\d{2}-\d{1,2}-\d{1,2} \d{1,2}:\d{2}\]'
        time_match = re.search(time_pattern, content)
        if not time_match:
            return None

        content_before_time = content[:time_match.start()]
        blogger_pattern = r'\[(.*?)\]\(https?://.*?\)'
        matches = list(re.finditer(blogger_pattern, content_before_time))

        if not matches:
            return None

        for match in matches:
            raw_name = match.group(1).strip()
            if raw_name.startswith('https://'):
                continue
            illegal_chars = r'[\\/:*?"<>|]'
            clean_name = re.sub(illegal_chars, '_', raw_name)
            if clean_name and clean_name.strip('_') != '':
                return clean_name

        return None
    except Exception as e:
        print(f"读取 {file_path} 出错: {e}")
        return None

def organize_md_files(input_dir, output_dir):
    if not os.path.exists(input_dir):
        print(f"错误：输入目录 {input_dir} 不存在！")
        return

    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        print(f"创建输出目录: {output_dir}")

    unknown_blogger_dir = os.path.join(output_dir, "未识别到有效博主名称")
    if not os.path.exists(unknown_blogger_dir):
        os.makedirs(unknown_blogger_dir)
        print(f"创建文件夹: {unknown_blogger_dir}")

    for filename in os.listdir(input_dir):
        file_path = os.path.join(input_dir, filename)
        if os.path.isdir(file_path) or not filename.endswith('.md'):
            continue

        blogger_name = get_blogger_name(file_path)
        if not blogger_name:
            output_file_path = os.path.join(unknown_blogger_dir, filename)
            if os.path.exists(output_file_path):
                name, ext = os.path.splitext(filename)
                count = 1
                while os.path.exists(os.path.join(unknown_blogger_dir, f"{name}_{count}{ext}")):
                    count += 1
                output_file_path = os.path.join(unknown_blogger_dir, f"{name}_{count}{ext}")
            try:
                shutil.copy2(file_path, output_file_path)
                print(f"未识别博主，复制到: {output_file_path}")
            except Exception as e:
                print(f"复制 {filename} 失败: {e}")
            continue

        blogger_output_dir = os.path.join(output_dir, blogger_name)
        try:
            if not os.path.exists(blogger_output_dir):
                os.makedirs(blogger_output_dir)
                print(f"创建博主目录: {blogger_output_dir}")
        except Exception as e:
            print(f"创建 {blogger_output_dir} 失败: {e}，跳过")
            continue

        output_file_path = os.path.join(blogger_output_dir, filename)
        if os.path.exists(output_file_path):
            name, ext = os.path.splitext(filename)
            count = 1
            while os.path.exists(os.path.join(blogger_output_dir, f"{name}_{count}{ext}")):
                count += 1
            output_file_path = os.path.join(blogger_output_dir, f"{name}_{count}{ext}")

        try:
            shutil.copy2(file_path, output_file_path)
            print(f"已复制: {filename} -> {output_file_path}")
        except Exception as e:
            print(f"复制 {filename} 失败: {e}")

if __name__ == "__main__":
    print("===== 第一步：清理文件内容 =====")
    batch_clean(SOURCE_FOLDER)

    print("\n===== 第二步：删除微博导航菜单 =====")
    count_nav, count_blogger = clean_navigation_and_blogger(SOURCE_FOLDER)
    print(f"已清理导航菜单: {count_nav} 个文件")

    print("\n===== 第三步：删除博主信息区 =====")
    print(f"已清理博主信息: {count_blogger} 个文件")

    print("\n===== 第四步：按时间戳重命名 =====")
    batch_rename_md_files(SOURCE_FOLDER)

    print("\n===== 第五步：按博主分类 =====")
    organize_md_files(SOURCE_FOLDER, OUTPUT_FOLDER)

    print("\n===== 所有处理完成 =====")