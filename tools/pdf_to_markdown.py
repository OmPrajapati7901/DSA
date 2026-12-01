"""Convert DSA guide PDFs to GitHub Markdown, keeping figures as PNG images.

usage: python -I convert.py OUT_DIR PDF [PDF ...]
Writes OUT_DIR/<stem>.md and OUT_DIR/images/<stem>/figure-NN.png

Steps per PDF (the source PDF is only read, never modified):
1. find every "Figure N." caption and the drawing it belongs to
2. render each figure region to PNG from the original page
3. in an in-memory copy, blank out figures and repeating page headers/footers,
   leaving a placeholder token where each figure was
4. convert the copy with pymupdf4llm, then swap placeholders for image links
"""
import ast
import collections
import os
import re
import sys
from pathlib import Path

import pymupdf

# The PDFs use DejaVu Sans Mono for code but do not set the font's monospace
# flag, so pymupdf4llm would flatten code blocks into paragraphs. Set the flag
# from the font name before the layout parser sees the spans.
MONO = pymupdf.TEXT_FONT_MONOSPACED


def _mark_mono(result):
    for b in result.get("blocks", []):
        for l in b.get("lines", []):
            for s in l.get("spans", []):
                if "mono" in s.get("font", "").lower():
                    s["flags"] |= MONO
    return result


for _name in ("extractDICT", "extractRAWDICT"):
    _orig = getattr(pymupdf.TextPage, _name)

    def _wrapped(self, *a, _orig=_orig, **k):
        return _mark_mono(_orig(self, *a, **k))

    setattr(pymupdf.TextPage, _name, _wrapped)

import pymupdf4llm  # noqa: E402  (import after patching)

CAPTION = re.compile(r"^Figure\s*(\d+)\s*[.:]")
PAGE_BREAK = "PAGEBREAKMARKER"
PY_LINE = re.compile(r"^\s*((def|class|import|from|for|while|if|elif|else|return|try|except|with|print)\b|[A-Za-z_][\w.\[\], ]*\s*[+\-*/]?=[^=])")
DPI = 150


# One-off repairs where the layout model merged code into a paragraph or
# misread a table. Every replacement is copied from the PDF text.
def _contents_list(m):
    items = re.findall(r"\*\*(\d+)\*\*\|([^|<]+)", m.group(0).replace("<br>", "|"))
    return "\n".join(f"{int(n)}. {t.strip()}" for n, t in items) + "\n"


FIXUPS = {
    "Binary_Tree_BST_Python_Guide": [
        ("Levels, views and minimum depth. `def bfs(root): if not root: return [] queue = deque([root]) "
         "result = [] while queue: level = [] for _ in range(len(queue)): node = queue.popleft() "
         "level.append(node.val) if node.left:`\n\n```python\n",
         "Levels, views and minimum depth.\n\n```python\n"
         "def bfs(root):\n"
         "    if not root:\n"
         "        return []\n"
         "    queue = deque([root])\n"
         "    result = []\n"
         "    while queue:\n"
         "        level = []\n"
         "        for _ in range(len(queue)):\n"
         "            node = queue.popleft()\n"
         "            level.append(node.val)\n"
         "            if node.left:\n"),
        ("|Balanced condition||L − R| ≤ 1|", "|Balanced condition|\\|L − R\\| ≤ 1|"),
    ],
    "Dynamic_Programming_Python_Guide": [
        ("|Add item i|mask | (1 << i)|", "|Add item i|mask \\| (1 << i)|"),
    ],
    "Backtracking_in_Python": [
        ("S T U DY R E P O RT / R E F E R E N C E E D I T I O N", "STUDY REPORT / REFERENCE EDITION"),
        (re.compile(r"(?:\|\*\*\d\d\*\*\|[^\n]*\|\n(?:\|---\|---\|---\|\n)?)+"), _contents_list),
    ],
    "Linked_List_Technique_in_Python": [
        ("|**Operation**|**Cache order (**|**LRU → MRU)**|**Result**|\n|---|---|---|---|\n"
         "|put(1, 10)|1||—|\n|put(2, 20)|1 → 2||—|\n|get(1)|2 → 1||10|\n|put(3, 30)|1 → 3||Evict 2|\n"
         "|get(2)|1 → 3||-1|\n|get(3)|1 → 3||30|\n|**Operation**||**Complexity**||\n"
         "|get()||O(1) average||\n|put()||O(1) average||\n",
         "|**Operation**|**Cache order (LRU → MRU)**|**Result**|\n|---|---|---|\n"
         "|put(1, 10)|1|—|\n|put(2, 20)|1 → 2|—|\n|get(1)|2 → 1|10|\n|put(3, 30)|1 → 3|Evict 2|\n"
         "|get(2)|1 → 3|-1|\n|get(3)|1 → 3|30|\n\n"
         "|**Operation**|**Complexity**|\n|---|---|\n|get()|O(1) average|\n|put()|O(1) average|\n"),
    ],
    "Prefix_Sum_Python_Guide": [
        ("|**L**<br>**R**||**Selected subarray**|**Calculation**|",
         "|**L**|**R**|**Selected subarray**|**Calculation**|"),
        ("|**Character**|**a**<br>**b**|**e**|**c**|**i**|**d**|**o**<br>**f**|\n|---|---|---|---|---|---|---|\n"
         "|Is vowel|1|0|1|0|1|0<br>1<br>0|\n|Running count|1|1|2|2|3|3<br>4<br>4|\n",
         "|**Character**|**a**|**b**|**e**|**c**|**i**|**d**|**o**|**f**|\n|---|---|---|---|---|---|---|---|---|\n"
         "|Is vowel|1|0|1|0|1|0|1|0|\n|Running count|1|1|2|2|3|3|4|4|\n"),
    ],
    "Probability_and_Combinatorics_in_Python": [
        ("|**n**<br>**0**<br>**1**<br>**2**<br>**3**<br>**4**|**5**|**6**|**7**|\n|---|---|---|---|\n"
         "|Catalan<br>1<br>1<br>2<br>5<br>14|42|132|429|\n",
         "|**n**|**0**|**1**|**2**|**3**|**4**|**5**|**6**|**7**|\n|---|---|---|---|---|---|---|---|---|\n"
         "|Catalan|1|1|2|5|14|42|132|429|\n"),
    ],
    "Two_Pointers_Complete_DSA_Guide": [
        ("|**11 major patterns**|**34 roadmap problems**<br>**36 captioned figures**|\n|---|---|\n",
         "**11 major patterns** · **34 roadmap problems** · **36 captioned figures**\n"),
    ],
}


def text_lines(page):
    out = []
    for b in page.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            t = "".join(s["text"] for s in l["spans"]).strip()
            if t:
                out.append({"rect": pymupdf.Rect(l["bbox"]), "text": t,
                            "block": b["number"], "spans": l["spans"]})
    return out


def margin_lines(doc):
    """Lines in the top/bottom margin whose text (digits ignored) repeats."""
    seen = collections.defaultdict(list)
    for page in doc:
        h = page.rect.height
        for l in text_lines(page):
            if l["rect"].y1 < h * 0.07 or l["rect"].y0 > h * 0.93:
                seen[re.sub(r"\d+", "#", l["text"])].append((page.number, l["rect"]))
    out = collections.defaultdict(list)
    for key, hits in seen.items():
        if len({p for p, _ in hits}) >= max(3, len(doc) // 3):
            for p, r in hits:
                out[p].append(r)
    return out


def overlaps_x(a, b):
    return min(a.x1, b.x1) - max(a.x0, b.x0) > 2


def vgap(a, b):
    return max(a.y0 - b.y1, b.y0 - a.y1, 0)


def doc_stats(doc):
    """Body font size and left margin of body text, by character count.
    Text on table or code backgrounds is left out."""
    sizes, lefts = collections.Counter(), collections.Counter()
    for page in doc:
        wide = [pymupdf.Rect(d["rect"]) for d in page.get_drawings()
                if d["rect"].width >= page.rect.width * 0.78 and d["rect"].height > 6]
        for l in text_lines(page):
            if "mono" in l["spans"][0]["font"].lower() or any(w.contains(l["rect"]) for w in wide):
                continue
            n = len(l["text"])
            sizes[round(l["spans"][0]["size"], 1)] += n
            lefts[round(l["rect"].x0)] += n
    return {"body": sizes.most_common(1)[0][0], "left": lefts.most_common(1)[0][0]}


def find_figures(page, skip_rects, stats):
    lines = [l for l in text_lines(page)
             if not any(l["rect"].intersects(r) for r in skip_rects)]
    raw = page.get_drawings()
    drawings = [pymupdf.Rect(d["rect"]) for d in raw]
    # circles (tree and graph nodes) only occur in figures
    curves = [pymupdf.Rect(d["rect"]) for d in raw
              if 6 < d["rect"].width < 80 and abs(d["rect"].width - d["rect"].height) < 2
              and any(it[0] == "c" for it in d["items"])]
    W = page.rect.width
    body, left = stats["body"], stats["left"]
    # frames: single shapes big enough to be a figure card
    frames = [r for r in drawings if r.width > W * 0.4 and 30 < r.height < page.rect.height * 0.8]
    # full-width backgrounds of tables and code blocks
    wide = [r for r in drawings if r.width >= W * 0.78 and r.height > 6
            and not any(r.intersects(c) for c in curves)]
    caps = []
    for cl in lines:
        m = CAPTION.match(cl["text"])
        if m:
            # caption = this line plus the rest of its text block below it
            cap_lines = [l for l in lines if l["block"] == cl["block"] and l["rect"].y0 >= cl["rect"].y0 - 1]
            cap = pymupdf.Rect(cl["rect"])
            for l in cap_lines:
                cap |= l["rect"]
            caps.append((m, cap, cap_lines))
    all_cap_lines = [l for _, _, cls in caps for l in cls]

    def is_stopper_line(l):
        # headings and body text start at the left margin; figure labels don't
        size = max(s["size"] for s in l["spans"])
        if "mono" in l["spans"][0]["font"].lower():  # code block line
            return l["rect"].x0 < left + 14
        return abs(l["rect"].x0 - left) < 3 and size >= body - 0.6

    figs = []
    for m, cap, cap_lines in caps:
        container = [c for c in frames if c.contains(cap) and c.height > cap.height + 20]
        if container:  # framed figure card holding its own caption
            region = min(container, key=lambda c: c.get_area())
            crop = pymupdf.Rect(region)
            if cap.y0 > region.y0 + region.height / 2:
                crop.y1 = cap.y0 - 2
            else:
                crop.y0 = cap.y1 + 2
        else:
            # the figure is everything between the caption and the nearest
            # element above it that is not part of a figure. A frame right
            # above the caption belongs to the figure, so the search for that
            # element starts at the frame's top.
            card = [c for c in frames if c.y1 <= cap.y0 + 2 and cap.y0 - c.y1 < 20 and overlaps_x(c, cap)]
            limit = max(card, key=lambda c: (c.y1, -c.get_area())).y0 if card else cap.y0
            stops = [page.rect.height * 0.07]  # below the running page header
            stops += [l["rect"].y1 for l in lines
                      if l["rect"].y1 <= limit + 1 and l not in cap_lines and is_stopper_line(l)]
            stops += [w.y1 for w in wide if w.y1 <= limit + 1]
            stops += [l["rect"].y1 for l in all_cap_lines if l["rect"].y1 <= limit + 1 and l not in cap_lines]
            stop = max(stops)
            crop = pymupdf.Rect()
            for r in [l["rect"] for l in lines if l not in all_cap_lines] + drawings:
                if r.y0 >= stop - 0.5 and r.y1 <= cap.y0 + 1 and not r.is_empty:
                    crop |= r
        cap_md = caption_markdown(cap_lines)
        figs.append({"num": int(m[1]), "crop": crop, "cap_y": cap.y0,
                     "caption": cap_md, "empty": crop.is_empty or crop.height < 8})
    figs.sort(key=lambda f: f["cap_y"])
    return figs


def caption_markdown(cap_lines):
    text = " ".join(l["text"] for l in cap_lines)
    text = re.sub(r"\s+", " ", text).strip()
    m = CAPTION.match(text)
    return f"**{m[0]}**{text[m.end():]}" if m else text


def convert(pdf: Path, out_dir: Path):
    stem = pdf.stem
    img_dir = out_dir / "images" / stem
    img_dir.mkdir(parents=True, exist_ok=True)
    src = pymupdf.open(pdf)
    work = pymupdf.open(pdf)  # in-memory copy we are free to change
    margins = margin_lines(src)
    stats = doc_stats(src)
    placeholders = {}
    report = []
    for page, wpage in zip(src, work):
        figs = find_figures(page, margins.get(page.number, []), stats)
        for f in figs:
            name = f"figure-{f['num']:02d}.png"
            if (img_dir / name).exists():
                name = f"figure-{f['num']:02d}-p{page.number + 1}.png"
            clip = (f["crop"] + (-4, -4, 4, 4)) & page.rect
            if not f["empty"]:
                page.get_pixmap(dpi=DPI, clip=clip).save(img_dir / name)
            f["name"] = name
            if not f["empty"]:  # blank out the figure, keep its caption as text
                wpage.add_redact_annot(f["crop"] + (-1, -1, 1, 1))
            report.append((page.number + 1, f["num"], round(f["crop"].height), f["empty"]))
        for r in margins.get(page.number, []):
            wpage.add_redact_annot(r)
        wpage.apply_redactions(images=pymupdf.PDF_REDACT_IMAGE_REMOVE,
                               graphics=pymupdf.PDF_REDACT_LINE_ART_REMOVE_IF_TOUCHED)
        for f in figs:
            token = f"FIGPH{len(placeholders):04d}X"
            placeholders[token] = f
            r = f["crop"]
            if not f["empty"]:  # fallback anchor, used if the caption is not found
                wpage.insert_text((r.x0 + 2, (r.y0 + r.y1) / 2 + 4), token, fontsize=10, fontname="helv")

    # pictures without a "Figure N." caption are left to pymupdf4llm
    extra_dir = out_dir / "images" / f"{stem}__extra"
    extra_dir.mkdir(parents=True, exist_ok=True)
    cwd = os.getcwd()
    os.chdir(out_dir)
    try:
        chunks = pymupdf4llm.to_markdown(work, header=False, footer=False, write_images=True,
                                         image_path=f"images/{stem}__extra", image_format="png",
                                         dpi=DPI, force_text=False, show_progress=False,
                                         page_chunks=True)
        md = f"\n\n{PAGE_BREAK}\n\n".join(c["text"] for c in chunks)
    finally:
        os.chdir(cwd)
    n_extra = 0
    for img in sorted(extra_dir.glob("*.png")):
        mm = re.search(r"-(\d+)-(\d+)\.png$", img.name)
        new_name = f"extra-p{int(mm[1]):03d}-{int(mm[2]):02d}.png"
        img.rename(img_dir / new_name)
        md = md.replace(f"images/{stem}__extra/{img.name}", f"images/{stem}/{new_name}")
        n_extra += 1
    extra_dir.rmdir()
    md = re.sub(r"\n*<!-- Start of picture text -->.*?<!-- End of picture text -->\n*", "\n\n", md, flags=re.S)
    missing = []
    pos = 0  # figures are placed in document order
    for token, f in placeholders.items():
        cap, name = f["caption"], f["name"]
        image = f"![Figure {f['num']}](images/{stem}/{name})"
        cap_re = re.compile(rf"^[*_\s]*Figure\s*0*{f['num']}\s*[*_]*\s*[.:][^\n]*$", re.M)
        m = cap_re.search(md, pos)
        if m:  # image goes right before its caption paragraph
            repl = f"\n\n{image}\n\n{cap}\n\n" if not f["empty"] else f"\n\n{cap}\n\n"
            md = md[:m.start()] + repl + md[m.end():]
            pos = m.start() + len(repl)
            md = re.sub(rf"[^\n]*{token}[^\n]*\n?", "", md)
            continue
        t = re.search(rf"[^\n]*{token}[^\n]*", md)
        if t:
            repl = f"\n\n{image}\n\n{cap}\n\n"
            md = md[:t.start()] + repl + md[t.end():]
            pos = t.start() + len(repl)
        else:
            missing.append((f["num"], name))
    md = clean(md)
    for a, b in FIXUPS.get(stem, []):
        if isinstance(a, re.Pattern):
            md, n = a.subn(b, md, count=1)
        else:
            n = md.count(a)
            md = md.replace(a, b)
        if not n:
            print(f"   FIXUP NOT APPLIED in {stem}: {str(a)[:60]}")
    (out_dir / f"{stem}.md").write_text(md)
    print(f"{stem}: {len(report)} figures + {n_extra} extra pictures, {md.count('```python')} code blocks, "
          f"{len(md.splitlines())} lines" + (f", NOT PLACED {missing}" if missing else ""))
    for p, n, h, empty in report:
        if empty or h > 600:
            print(f"   check: page {p} figure {n} crop height {h}")


def clean(md: str) -> str:
    out = []
    for line in md.split("\n"):
        if line.startswith("#"):
            # headings come out as "# **<mark>Title</mark>**"
            hashes, _, text = line.partition(" ")
            text = re.sub(r"</?mark>", "", text).replace("**", "").strip()
            line = f"{hashes} {text}"
        out.append(line.rstrip())
    md = "\n".join(out)
    md = md.replace("~~", "")  # table borders misread as strikethrough
    # a code block split by a page break: join the halves
    md = re.sub(rf"\n```\n+{PAGE_BREAK}\n+```\n", "\n", md)
    # adjacent code blocks where the second starts indented are one block
    md = re.sub(rf"\n```\n+(?:{PAGE_BREAK}\n+)?```\n(?=[ \t])", "\n", md)
    md = md.replace(PAGE_BREAK, "")
    md = re.sub(r"```\n.*?\n```", tag_code, md, flags=re.S)
    md = re.sub(r"\n```\n(?=\S)", "\n```\n\n", md)
    md = re.sub(r"\n{3,}", "\n\n", md)
    return md.strip() + "\n"


def tag_code(m):
    """Label a fenced block python, or text for input/output examples."""
    block = m.group(0)
    body = block[4:-4]
    try:
        ast.parse(body)
        lang = "python"
    except SyntaxError:
        lines = [l for l in body.split("\n") if l.strip()]
        py = sum(bool(PY_LINE.match(l)) for l in lines)
        lang = "python" if lines and py / len(lines) >= 0.3 else "text"
    return f"```{lang}\n{body}\n```"


if __name__ == "__main__":
    out = Path(sys.argv[1]).resolve()
    out.mkdir(parents=True, exist_ok=True)
    for f in sys.argv[2:]:
        convert(Path(f).resolve(), out)
