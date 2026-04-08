#!/usr/bin/env python3
"""
智能配图生成和自动替换脚本
功能：
1. 读取文章，识别配图位置
2. 批量生成配图（封面+文中配图）
3. 自动替换文章中的配图标记
"""
import os
import sys
import yaml
import requests
import time
import json
import re
from pathlib import Path

# 加载配置
def load_config():
    config_path = Path("/Users/jinwu/work/claude-demo/wxwrite/.env")
    if config_path.exists():
        with open(config_path, 'r') as f:
            for line in f:
                line = line.strip()
                if line and '=' in line and not line.startswith('#'):
                    key, value = line.split('=', 1)
                    os.environ[key.strip()] = value.strip()

load_config()
API_KEY = os.getenv("DASHSCOPE_API_KEY")

def load_user_profile():
    """加载用户偏好"""
    profile_path = Path("/Users/jinwu/work/claude-demo/wxwrite/.profile/user_profile.yaml")
    if profile_path.exists():
        with open(profile_path, 'r', encoding='utf-8') as f:
            return yaml.safe_load(f)
    return {}

user_profile = load_user_profile()
image_style = user_profile.get('image_preferences', {}).get('style', 'minimalist')
image_colors = user_profile.get('image_preferences', {}).get('colors', ['#2563eb', '#1e40af'])

def generate_image_with_sdk(prompt, size="1024*1024"):
    """使用SDK生成图片"""
    import dashscope
    from dashscope import ImageSynthesis

    dashscope.api_key = API_KEY

    print(f"正在生成图片...")
    print(f"Prompt: {prompt[:80]}...")

    rsp = ImageSynthesis.call(
        model="wanx-v1",
        prompt=prompt,
        size=size,
        n=1
    )

    if rsp.status_code == 200:
        task_rsp = ImageSynthesis.wait(rsp)
        if task_rsp.output.task_status == "SUCCEEDED":
            image_url = task_rsp.output.results[0].url
            print(f"图片生成成功！")

            img_response = requests.get(image_url)
            if img_response.status_code == 200:
                return img_response.content
        else:
            print(f"任务失败: {task_rsp}")
    else:
        print(f"API错误: {rsp.status_code}")
        print(rsp)

    return None

def save_image(image_data, output_dir, filename):
    """保存图片到文件"""
    filepath = output_dir / filename
    with open(filepath, "wb") as f:
        f.write(image_data)
    print(f"图片已保存: {filepath}")
    return filepath

def parse_article(article_path):
    """解析文章，识别配图位置"""
    with open(article_path, 'r', encoding='utf-8') as f:
        content = f.read()

    image_positions = []

    # 识别 [配图：...] 标记
    pattern = r'\[配图[：:]\s*(.*?)\]'
    matches = list(re.finditer(pattern, content))

    for i, match in enumerate(matches):
        desc = match.group(1)
        image_positions.append({
            'index': i + 1,
            'description': desc,
            'match': match,
            'placeholder': match.group(0)
        })

    # 也识别章节标题，智能建议配图位置
    lines = content.split('\n')
    for i, line in enumerate(lines):
        if line.startswith('## ') and i + 2 < len(lines):
            # 在章节标题后建议配图
            section_title = line[3:].strip()
            if section_title:
                image_positions.append({
                    'index': len(image_positions) + 1,
                    'description': f"{section_title} 相关配图",
                    'after_section': section_title,
                    'auto_suggested': True
                })

    return content, image_positions

def generate_prompt_for_position(position, article_title):
    """为配图位置生成Prompt"""
    base_style = f"{image_style} style, {', '.join(image_colors)} color scheme"

    desc = position.get('description', '')

    if '封面' in desc or position.get('is_cover'):
        return f"""Professional blog cover image, {base_style}, clean modern design, article title: {article_title}"""
    elif '流程' in desc or '循环' in desc:
        return f"""Clean flowchart diagram, {base_style}, showing the concept described: {desc}"""
    elif '代码' in desc:
        return f"""Code editor screenshot, {base_style}, showing clean code on screen"""
    elif '对比' in desc or 'vs' in desc.lower():
        return f"""Split screen comparison, {base_style}, showing two different concepts"""
    else:
        return f"""Conceptual illustration, {base_style}, visually representing: {desc}"""

def process_article(article_dir):
    """处理文章，生成配图并替换"""
    article_dir = Path(article_dir)
    article_path = article_dir / "最终文章.md"
    image_dir = article_dir / "images"
    image_dir.mkdir(parents=True, exist_ok=True)

    if not article_path.exists():
        print(f"错误：找不到文章文件: {article_path}")
        return

    print("=" * 60)
    print("智能配图生成和替换")
    print("=" * 60)

    # 读取文章标题
    article_title = "文章"
    with open(article_path, 'r', encoding='utf-8') as f:
        for line in f:
            if line.startswith('# '):
                article_title = line[2:].strip()
                break

    print(f"\n文章标题: {article_title}")

    # 解析文章
    print("\n[1/5] 解析文章，识别配图位置...")
    content, image_positions = parse_article(article_path)
    print(f"  识别到 {len(image_positions)} 个配图位置")

    # 生成封面图
    print("\n[2/5] 生成封面图...")
    cover_prompt = generate_prompt_for_position({'is_cover': True, 'description': '封面'}, article_title)
    cover_image = generate_image_with_sdk(cover_prompt, size="1280*720")
    if cover_image:
        save_image(cover_image, image_dir, "01_封面.png")

    time.sleep(2)

    # 生成文中配图
    print(f"\n[3/5] 生成文中配图...")
    generated_images = []

    # 限制最多生成3张文中配图（避免API调用过多）
    max_images = min(3, len(image_positions))

    for i in range(max_images):
        pos = image_positions[i]
        print(f"\n  生成配图 {i+1}/{max_images}...")

        prompt = generate_prompt_for_position(pos, article_title)
        image_data = generate_image_with_sdk(prompt, size="1024*1024")

        if image_data:
            filename = f"0{i+2}_配图.png"
            filepath = save_image(image_data, image_dir, filename)
            generated_images.append({
                'index': i + 1,
                'filename': filename,
                'filepath': filepath,
                'position': pos
            })

        time.sleep(2)

    # 替换文章中的配图标记
    print("\n[4/5] 替换文章中的配图标记...")

    # 读取原始文章
    with open(article_path, 'r', encoding='utf-8') as f:
        original_content = f.read()

    new_content = original_content

    # 替换 [配图：...] 标记
    for img_info in generated_images:
        pos = img_info['position']
        placeholder = pos.get('placeholder')
        if placeholder:
            replacement = f"\n![{pos.get('description', '配图')}](images/{img_info['filename']})\n"
            new_content = new_content.replace(placeholder, replacement)

    # 保存带图文章
    article_with_images_path = article_dir / "最终文章_带图.md"
    with open(article_with_images_path, 'w', encoding='utf-8') as f:
        f.write(new_content)

    print(f"  带图文章已保存: {article_with_images_path}")

    # 生成配图清单
    print("\n[5/5] 生成配图清单...")
    manifest = {
        'article_title': article_title,
        'cover_image': 'images/01_封面.png',
        'content_images': [f'images/{img["filename"]}' for img in generated_images],
        'all_images': ['images/01_封面.png'] + [f'images/{img["filename"]}' for img in generated_images]
    }

    manifest_path = article_dir / "配图清单.json"
    with open(manifest_path, 'w', encoding='utf-8') as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)

    print(f"  配图清单已保存: {manifest_path}")

    print("\n" + "=" * 60)
    print("✓ 配图生成和替换完成！")
    print(f"  共生成 {len(generated_images) + 1} 张图片")
    print(f"  带图文章: {article_with_images_path}")
    print("=" * 60)

def main():
    if len(sys.argv) > 1:
        article_dir = sys.argv[1]
    else:
        # 默认使用最新的文章目录
        output_dir = Path("/Users/jinwu/work/claude-demo/wxwrite/output")
        dirs = [d for d in output_dir.iterdir() if d.is_dir()]
        if not dirs:
            print("错误：没有找到文章目录")
            return
        article_dir = sorted(dirs, key=lambda x: x.stat().st_mtime, reverse=True)[0]

    process_article(article_dir)

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n错误: {e}")
        import traceback
        traceback.print_exc()
