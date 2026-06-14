import csv
import html
import re
from pathlib import Path

try:
    from bs4 import BeautifulSoup
except ImportError:
    print("缺少依赖库，正在自动安装 beautifulsoup4...")
    import subprocess, sys
    subprocess.check_call([sys.executable, "-m", "pip", "install", "beautifulsoup4"])
    from bs4 import BeautifulSoup


def decode_drawio_content(content_attr: str) -> str:
    """处理 draw.io SVG 中 content 属性的多层编码"""
    if not content_attr:
        return ""
    decoded = content_attr
    prev = None
    max_iterations = 10
    iteration = 0
    while prev != decoded and iteration < max_iterations:
        prev = decoded
        decoded = html.unescape(decoded)
        iteration += 1
    return decoded


def extract_drawio_svg(svg_path: str, keep_empty: bool = False) -> list[dict]:
    """从单个 draw.io SVG 文件中提取节点信息"""
    records = []

    with open(svg_path, "r", encoding="utf-8") as f:
        raw_content = f.read()

    soup = BeautifulSoup(raw_content, "html.parser")
    svg_tag = soup.find("svg")

    if not svg_tag or not svg_tag.get("content"):
        print(f"  ⚠ {Path(svg_path).name}: 未找到 draw.io content 属性，跳过")
        return records

    decoded_xml = decode_drawio_content(svg_tag["content"])
    inner_soup = BeautifulSoup(decoded_xml, "html.parser")

    # 提取 mxCell（value 属性）
    for cell in inner_soup.find_all("mxcell"):
        cell_id = cell.get("id", "")
        value = cell.get("value", "")
        if keep_empty or (value and value.strip()):
            records.append({
                "ID": cell_id,
                "Value": html.unescape(value) if value else "",
                "describe": "",
                "linkpath": ""
            })

    # 提取 UserObject（label 属性）
    for obj in inner_soup.find_all("userobject"):
        obj_id = obj.get("id", "")
        label = obj.get("label", "")
        if keep_empty or (label and label.strip()):
            records.append({
                "ID": obj_id,
                "Value": html.unescape(label) if label else "",
                "describe": "",
                "linkpath": ""
            })

    return records


def batch_extract(svg_folder: str, output_folder: str, keep_empty: bool = False):
    """批量处理文件夹中的所有 SVG 并输出为同名 CSV"""
    svg_dir = Path(svg_folder)
    out_dir = Path(output_folder)

    if not svg_dir.exists():
        print(f"❌ SVG 文件夹不存在: {svg_folder}")
        return

    svg_files = sorted(svg_dir.glob("*.svg"))
    if not svg_files:
        print(f"❌ 文件夹中没有 .svg 文件: {svg_folder}")
        return

    # 自动创建输出目录
    out_dir.mkdir(parents=True, exist_ok=True)

    total_records = 0
    success_count = 0
    mode_text = "保留空值" if keep_empty else "过滤空值"
    print(f"📋 当前模式: {mode_text}\n")

    headers = ["ID", "Value", "describe", "linkpath"]

    for svg_file in svg_files:
        print(f"📄 处理: {svg_file.name}")
        records = extract_drawio_svg(str(svg_file), keep_empty=keep_empty)

        # ★ 核心改动：直接以 SVG 同名生成 CSV 路径
        csv_path = out_dir / f"{svg_file.stem}.csv"

        # 写入 CSV（使用 utf-8-sig 确保 Excel 打开中文不乱码）
        with open(csv_path, "w", newline="", encoding="utf-8-sig") as f:
            writer = csv.DictWriter(f, fieldnames=headers)
            writer.writeheader()
            writer.writerows(records)

        total_records += len(records)
        success_count += 1
        print(f"  ✅ 提取 {len(records)} 条记录 -> {csv_path.name}")

    print(f"\n🎉 完成！共处理 {success_count}/{len(svg_files)} 个文件，提取 {total_records} 条记录")
    print(f"💾 输出目录: {out_dir.resolve()}")


if __name__ == "__main__":
    SVG_FOLDER = r"C:\Users\20173\Documents\myFiles\code\vitepress-nav-template-main\tools\svg"          # SVG 文件夹路径
    OUTPUT_FOLDER =  r"C:\Users\20173\Documents\myFiles\code\vitepress-nav-template-main\tools\opt" # ★ CSV 输出文件夹路径
    KEEP_EMPTY = False                       # True=保留空值, False=仅保留有内容的节点
    # ================================

    batch_extract(SVG_FOLDER, OUTPUT_FOLDER, keep_empty=KEEP_EMPTY)