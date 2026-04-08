#!/usr/bin/env python3
"""
微信公众号文章发布工具（最终完美版）
使用方法：python3 publish_article.py <文章目录>

解决的问题：
1. 不传author字段
2. 标题限制在64字内
3. 摘要限制在120字内
4. 封面图上传为永久素材
5. 修复JSON中文编码问题（ensure_ascii=False）
6. ✨ 文中图片自动上传并替换为微信URL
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
    config_path = Path("/Users/jinwu/work/claude-demo/wxwrite/config.yaml")
    with open(config_path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)

config = load_config()
APPID = config['wechat']['appid']
SECRET = config['wechat']['secret']

def get_access_token():
    """获取 access_token"""
    url = "https://api.weixin.qq.com/cgi-bin/token"
    params = {
        "grant_type": "client_credential",
        "appid": APPID,
        "secret": SECRET
    }
    response = requests.get(url, params=params)
    result = response.json()
    if 'access_token' in result:
        return result['access_token']
    else:
        raise Exception(f"获取 access_token 失败: {result}")

def upload_permanent_image(image_path, access_token):
    """上传图片为永久素材，返回 media_id（用于封面图）"""
    url = "https://api.weixin.qq.com/cgi-bin/material/add_material"
    params = {
        "access_token": access_token,
        "type": "image"
    }

    with open(image_path, 'rb') as f:
        files = {'media': (image_path.name, f, 'image/png')}
        response = requests.post(url, params=params, files=files)

    result = response.json()
    if 'media_id' in result:
        print(f"✓ 永久素材上传成功: {image_path.name}")
        return result['media_id']
    else:
        raise Exception(f"永久素材上传失败: {result}")

def upload_content_image(image_path, access_token):
    """上传文中图片，返回微信URL（用于文章内容）"""
    url = "https://api.weixin.qq.com/cgi-bin/media/uploadimg"
    params = {
        "access_token": access_token
    }

    with open(image_path, 'rb') as f:
        files = {'media': (image_path.name, f, 'image/png')}
        response = requests.post(url, params=params, files=files)

    result = response.json()
    if 'url' in result:
        print(f"✓ 文中图片上传成功: {image_path.name}")
        return result['url']
    else:
        raise Exception(f"文中图片上传失败: {result}")

def create_draft(articles, access_token):
    """创建草稿 - 修复JSON中文编码"""
    url = f"https://api.weixin.qq.com/cgi-bin/draft/add?access_token={access_token}"

    payload = {
        "articles": articles
    }

    # 确保使用正确的JSON编码 - 关键修复：ensure_ascii=False
    headers = {
        'Content-Type': 'application/json; charset=utf-8'
    }

    json_payload = json.dumps(payload, ensure_ascii=False).encode('utf-8')
    response = requests.post(url, data=json_payload, headers=headers)
    result = response.json()

    if 'media_id' in result:
        print(f"✓ 草稿创建成功!")
        return result['media_id']
    else:
        raise Exception(f"草稿创建失败: {result}")

def find_all_images(content, article_dir):
    """从文章内容中提取所有图片路径"""
    image_paths = []
    # 匹配 ![alt](images/xxx.png) 格式
    pattern = r'!\[.*?\]\((.*?)\)'
    matches = re.findall(pattern, content)

    image_dir = article_dir / "images"

    for match in matches:
        # 处理相对路径
        img_path = Path(match)
        if not img_path.is_absolute():
            img_path = article_dir / img_path

        if img_path.exists():
            image_paths.append(str(img_path))
        else:
            # 也试试 images/ 目录
            img_path_in_images = image_dir / img_path.name
            if img_path_in_images.exists():
                image_paths.append(str(img_path_in_images))
            else:
                print(f"  ⚠ 找不到图片: {match}")

    return image_paths

def upload_and_replace_images(content, article_dir, access_token):
    """上传所有文中图片并替换为微信URL"""
    image_dir = article_dir / "images"

    # 找出所有图片引用
    pattern = r'!\[(.*?)\]\((.*?)\)'
    matches = list(re.finditer(pattern, content))

    if not matches:
        print("  未发现文中图片")
        return content

    print(f"  发现 {len(matches)} 张文中图片")

    # 逐个上传并替换
    new_content = content
    for i, match in enumerate(matches):
        alt_text = match.group(1)
        img_path_str = match.group(2)

        # 找到实际文件
        img_path = Path(img_path_str)
        if not img_path.is_absolute():
            img_path = article_dir / img_path

        if not img_path.exists():
            # 试试 images/ 目录
            img_path_in_images = image_dir / img_path.name
            if img_path_in_images.exists():
                img_path = img_path_in_images
            else:
                print(f"  ⚠ 跳过不存在的图片: {img_path_str}")
                continue

        # 上传图片
        print(f"  [{i+1}/{len(matches)}] 上传: {img_path.name}")
        wechat_url = upload_content_image(img_path, access_token)

        # 替换
        old_markdown = match.group(0)
        new_markdown = f"![{alt_text}]({wechat_url})"
        new_content = new_content.replace(old_markdown, new_markdown)

        time.sleep(0.5)  # 避免请求过快

    return new_content

def markdown_to_html(content):
    """简单的Markdown转HTML（保留<img>标签）"""
    lines = content.split('\n')
    html_lines = []

    i = 0
    while i < len(lines):
        line = lines[i]

        # 检查是否是图片行
        if '![' in line and '](' in line:
            # 转换 ![alt](url) 为 <img>
            img_pattern = r'!\[(.*?)\]\((.*?)\)'
            img_html = re.sub(img_pattern, r'<img src="\2" alt="\1" style="max-width: 100%; margin: 12px 0; border-radius: 8px;">', line)
            html_lines.append(img_html)
        elif line.startswith('# '):
            html_lines.append(f'<h2 style="font-size: 20px; font-weight: bold; margin-top: 20px;">{line[2:]}</h2>')
        elif line.startswith('## '):
            html_lines.append(f'<h3 style="font-size: 18px; font-weight: bold; margin-top: 18px; color: #2563eb;">{line[3:]}</h3>')
        elif line.startswith('### '):
            html_lines.append(f'<h4 style="font-size: 16px; font-weight: bold; margin-top: 16px;">{line[4:]}</h4>')
        elif line.strip() == '':
            html_lines.append('<p style="margin: 12px 0;"></p>')
        elif line.startswith('[配图：'):
            pass  # 跳过旧的配图标记
        else:
            html_lines.append(f'<p style="margin: 10px 0; line-height: 1.8;">{line}</p>')

        i += 1

    return '\n'.join(html_lines)

def truncate(text, max_len, suffix="..."):
    """截断文本"""
    if len(text) <= max_len:
        return text
    return text[:max_len - len(suffix)] + suffix

def main():
    print("=" * 60)
    print("微信公众号文章发布工具（最终完美版）")
    print("=" * 60)

    # 获取文章目录
    if len(sys.argv) > 1:
        article_dir = Path(sys.argv[1])
    else:
        # 默认使用最新的文章目录
        output_dir = Path("/Users/jinwu/work/claude-demo/wxwrite/output")
        dirs = [d for d in output_dir.iterdir() if d.is_dir()]
        if not dirs:
            print("错误：没有找到文章目录")
            return
        article_dir = sorted(dirs, key=lambda x: x.stat().st_mtime, reverse=True)[0]

    print(f"使用文章目录: {article_dir}")

    image_dir = article_dir / "images"
    # 优先使用带图文章
    article_path = article_dir / "最终文章_带图.md"
    if not article_path.exists():
        article_path = article_dir / "最终文章.md"

    if not article_path.exists():
        print(f"错误：找不到文章文件: {article_path}")
        return

    # 1. 获取 access_token
    print("\n[1/6] 获取 access_token...")
    access_token = get_access_token()
    print("✓ access_token 获取成功")

    # 2. 上传封面图为永久素材
    print("\n[2/6] 上传封面图为永久素材...")
    cover_path = image_dir / "01_封面.png"
    if not cover_path.exists():
        # 尝试找其他封面图
        cover_files = list(image_dir.glob("*封面*.png")) + list(image_dir.glob("*cover*.png"))
        if cover_files:
            cover_path = cover_files[0]
        else:
            raise Exception("找不到封面图")

    thumb_media_id = upload_permanent_image(cover_path, access_token)
    time.sleep(1)

    # 3. 读取文章内容
    print("\n[3/6] 读取文章内容...")
    with open(article_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 4. 上传文中图片并替换URL
    print("\n[4/6] 上传文中图片...")
    content_with_wechat_images = upload_and_replace_images(content, article_dir, access_token)

    # 5. 转换为HTML
    print("\n[5/6] 转换为公众号HTML...")
    article_content = markdown_to_html(content_with_wechat_images)

    # 从内容提取标题（第一个 # 开头的行）
    title = "文章"
    lines = content.split('\n')
    for line in lines:
        if line.startswith('# '):
            title = line[2:].strip()
            break

    # 生成摘要（前100字）
    digest = ""
    for line in lines:
        if line.strip() and not line.startswith('#') and not line.startswith('!'):
            digest = line.strip()
            break

    # 限制长度（微信限制）
    title = truncate(title, 64, "")
    digest = truncate(digest, 120, "")

    print(f"  标题: {title}")
    print(f"  摘要: {digest}")

    # 6. 创建草稿 - 注意：不传author字段！
    print("\n[6/6] 创建草稿...")
    article = {
        "title": title,
        "digest": digest,
        "content": article_content,
        "content_source_url": "",
        "thumb_media_id": thumb_media_id,
        "need_open_comment": 1,
        "only_fans_can_comment": 0,
        "show_cover_pic": 1
    }

    draft_media_id = create_draft([article], access_token)

    print("\n" + "=" * 60)
    print("✓ 发布成功完成！")
    print(f"草稿 media_id: {draft_media_id}")
    print("请登录微信公众平台，在「草稿箱」中查看和编辑")
    print("=" * 60)

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n✗ 错误: {e}")
        import traceback
        traceback.print_exc()
