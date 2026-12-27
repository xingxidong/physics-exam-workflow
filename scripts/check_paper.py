"""Check the teacher's source ledger against the final paper's question and point counts."""
import argparse
import csv
from decimal import Decimal, InvalidOperation
from pathlib import Path
from urllib.parse import urlsplit


def has_source(value, folder):
    url = urlsplit(value)
    host = (url.hostname or "").lower()
    if url.scheme in ("http", "https"):
        is_platform = any(host == root or host.endswith("." + root) for root in ("xkw.com", "zxxk.com"))
        return is_platform and bool(url.path.strip("/"))
    return not url.scheme and (folder / value).is_file()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ledger", type=Path)
    parser.add_argument("--questions", required=True, type=int)
    parser.add_argument("--points", required=True, type=Decimal)
    args = parser.parse_args()
    if args.questions < 1 or not args.points.is_finite() or args.points <= 0:
        parser.error("题数与总分须为正数")
    required = "题号 分值 考点 来源定位 母题定位 母题条件或设问 本卷改动 对解题的影响 图的同步记录 答案的同步记录 独立复算记录 复查状态".split()
    errors = []
    total = Decimal(0)
    with args.ledger.open(encoding="utf-8-sig", newline="") as stream:
        table = csv.DictReader(stream, delimiter="\t")
        if not set(required).issubset(table.fieldnames or []):
            parser.error("台账缺少必填列，请使用技能所附空表")
        rows = list(table)
    for number, row in enumerate(rows, 1):
        fields = {key: (row[key] or "").strip() for key in required}
        for key, value in fields.items():
            if value in {"", "待补", "待核", "待查", "无", "待定", "—"}:
                errors.append(f"第 {number} 行缺少{key}")
        if fields["题号"] != str(number):
            errors.append(f"第 {number} 行题号未与定稿顺序对应")
        try:
            score = Decimal(fields["分值"])
            if not score.is_finite() or score <= 0:
                raise InvalidOperation
            total += score
        except InvalidOperation:
            errors.append(f"第 {number} 行分值无效")
        if not has_source(fields["来源定位"], args.ledger.parent):
            errors.append(f"第 {number} 行需学科网详情链接或可读取的导出件")
        if fields["复查状态"] != "通过":
            errors.append(f"第 {number} 行尚未完成复查")
    if len(rows) != args.questions or total != args.points:
        errors.append(f"台账共 {len(rows)} 题、{total} 分，要求 {args.questions} 题、{args.points} 分")
    if errors:
        parser.exit(1, "\n".join(errors) + "\n")
    print(f"台账结构检查通过：{len(rows)} 题，{total} 分。")


if __name__ == "__main__":
    main()
