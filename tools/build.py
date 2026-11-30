#!/usr/bin/env python3
"""Builds public/index.html from tools/page.html, filling in the pixel wordmark in Nalu's own
pixel font (same glyphs as the Nalu site: 7 rows, rounded square pixels)."""
from pathlib import Path

GLYPHS = {
    'n': ["......", "......", "#####.", "######", "##..##", "##..##", "##..##"],
    'a': ["......", "......", ".####.", "....##", ".#####", "##..##", ".#####"],
    'l': ["##.", "##.", "##.", "##.", "##.", "###", ".##"],
    'u': ["......", "......", "##..##", "##..##", "##..##", "######", ".#####"],
    'b': ["##....", "##....", "#####.", "##..##", "##..##", "##..##", "#####."],
    ' ': ["...", "...", "...", "...", "...", "...", "..."],
}

def word(text, cls, color="var(--blue)"):
    x0, rects, col = 0, [], 0
    for ch in text:
        g = GLYPHS[ch]
        for y, row in enumerate(g):
            for x, c in enumerate(row):
                if c == '#':
                    rects.append(f'<rect x="{x0+x+.03:.2f}" y="{y+.03:.2f}" width=".94" height=".94" rx=".16" style="--d:{(x0+x)*18}ms"/>')
        x0 += len(g[0]) + 1
    w = x0 - 1
    return f'<svg class="{cls}" viewBox="0 0 {w} 7" fill="{color}" aria-hidden="true">{"".join(rects)}</svg>'

root = Path(__file__).resolve().parent.parent
import sys; sys.path.insert(0, str(root / 'tools'))
from zh import ZH

base = (root / 'tools/page.html').read_text()
base = base.replace('{{WORD_SMALL}}', word('nalu lab', 'word')).replace('{{WORD_BIG}}', word('nalu lab', 'big-word'))

def page(lang, url, home, switch):
    return (base.replace('{{LANG}}', lang).replace('{{URL}}', url).replace('{{HOME}}', home)
            .replace('{{LANG_SWITCH}}', switch))

en = page('en', 'https://nalu-lab.com/', '/', '<a class="lang" href="/zh/" lang="zh-CN">中文</a>')
zh = page('zh-CN', 'https://nalu-lab.com/zh/', '/zh/', '<a class="lang" href="/" lang="en">EN</a>')
missing = [k for k in ZH if k not in zh]
if missing:
    sys.exit('zh.py strings not found in page.html:\n' + '\n'.join(missing))
for k, v in ZH.items():
    zh = zh.replace(k, v)
(root / 'public/index.html').write_text(en)
(root / 'public/zh').mkdir(exist_ok=True)
(root / 'public/zh/index.html').write_text(zh)
print('wrote public/index.html and public/zh/index.html')
