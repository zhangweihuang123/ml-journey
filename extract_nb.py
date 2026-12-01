# -*- coding: utf-8 -*-
"""把 JupyterLab 导出的 HTML 还原成 markdown 草稿，便于阅读/讲解。"""
import sys, re
from lxml import html as LH

SRC = r"C:\Users\86138\Downloads\C2_W1_Lab01_Neurons_and_Layers-Copy1.html"
OUT = r"C:\Users\86138\Desktop\学习\extract_out.md"


def cls(el):
    return (el.get("class") or "").split()


def has(el, name):
    return name in cls(el)


def md_to_text(node):
    """把 markdown 渲染后的 DOM 粗略转回文本。"""
    out = []

    def walk(n, depth=0):
        tag = n.tag if isinstance(n.tag, str) else ""
        if tag in ("script", "style"):
            return
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            out.append("\n" + "#" * int(tag[1]) + " " + " ".join(n.itertext()).strip() + "\n")
            return
        if tag == "p":
            t = " ".join(n.itertext()).strip()
            if t:
                out.append(t + "\n")
            return
        if tag == "li":
            t = " ".join(n.itertext()).strip()
            if t:
                out.append("- " + t)
            return
        if tag == "pre":
            out.append("```\n" + n.text_content().rstrip() + "\n```\n")
            return
        if tag == "img":
            src = n.get("src") or ""
            out.append(f"\n[图片: {src[:40]}...]\n" if src.startswith("data:") else f"\n[图片: {src}]\n")
            return
        if tag == "hr":
            out.append("\n---\n")
            return
        if tag == "table":
            for tr in n.iter("tr"):
                cells = [" ".join(td.itertext()).strip() for td in tr if td.tag in ("td", "th")]
                if cells:
                    out.append("| " + " | ".join(cells) + " |")
            out.append("")
            return
        for c in n:
            walk(c, depth + 1)
        if tag == "div" and depth == 0:
            t = (n.tail or "").strip()

    for c in node:
        walk(c)
    txt = "\n".join(out)
    txt = re.sub(r"\n{3,}", "\n\n", txt)
    return txt.strip()


def code_text(node):
    """CodeMirror DOM -> 源码。按 cm-line 拆行。"""
    lines = [d for d in node.iter() if has(d, "cm-line")]
    if lines:
        return "\n".join(d.text_content() for d in lines)
    return node.text_content()


def main():
    doc = LH.parse(SRC).getroot()
    cells = [e for e in doc.iter() if has(e, "jp-Cell")]
    chunks = []
    n = 0
    for cell in cells:
        n += 1
        if has(cell, "jp-MarkdownCell"):
            md = next((d for d in cell.iter() if has(d, "jp-RenderedMarkdown")), None)
            if md is not None:
                chunks.append(f"\n<!-- ===== CELL {n} (markdown) ===== -->\n" + md_to_text(md))
            continue
        if not has(cell, "jp-CodeCell"):
            continue
        ed = next((d for d in cell.iter() if has(d, "jp-Editor")), None)
        src = code_text(ed) if ed is not None else ""
        chunks.append(f"\n<!-- ===== CELL {n} (code) ===== -->\n```python\n{src.rstrip()}\n```")
        # 输出
        for o in cell.iter():
            if not has(o, "jp-OutputArea-output"):
                continue
            if has(o, "jp-RenderedImage") or o.find(".//img") is not None:
                chunks.append("[输出: 图像]")
            else:
                t = o.text_content().strip()
                if t:
                    chunks.append("[输出]\n```\n" + t + "\n```")
    text = "\n".join(chunks)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(text)
    print("cells:", n, "chars:", len(text))


if __name__ == "__main__":
    main()
