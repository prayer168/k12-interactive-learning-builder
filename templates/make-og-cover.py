# -*- coding: utf-8 -*-
"""
產生教材的 1200x630 Open Graph 社群分享縮圖（Facebook / LINE / X 卡片）。

用法：修改下方 CONFIG 後執行 `python make-og-cover.py`。
需求：Python 3 + Pillow；Windows 內建微軟正黑體（msjh*.ttc）。
右側主題插圖請依教材主題改寫 draw_theme_art()，用簡潔幾何圖形畫出可辨識的主題物件。
"""
from PIL import Image, ImageDraw, ImageFont

# ====================== CONFIG（每份教材修改這裡） ======================
CONFIG = {
    "brand_chip": "Taiwan Junior High Science · 探究與實作互動教材",
    "title": "教材中文大標",                      # 例：磁鐵慢動作的祕密
    "subtitle": "教材副標",                        # 例：鋁箔紙與渦電流探究
    "english": "English tagline goes here",       # 一行英文標語
    "tags": [                                      # 底部特色 chips：(文字, RGB)
        ("互動實驗", (46, 125, 50)),
        ("動畫模擬", (245, 124, 0)),
        ("闖關挑戰", (198, 40, 40)),
        ("免費免安裝", (69, 90, 100)),
    ],
    "bg_top": (13, 47, 97),                        # 漸層底色（配合教材主色）
    "bg_bottom": (30, 90, 160),
    "output": r"<教材資料夾>\assets\images\og-cover.png",
}
# =======================================================================

W, H = 1200, 630
FONT_BOLD = "C:/Windows/Fonts/msjhbd.ttc"
FONT_REG = "C:/Windows/Fonts/msjh.ttc"


def draw_theme_art(img, d):
    """右側主題插圖：依教材主題改寫（示範：落管中的磁鐵與渦電流）。
    原則：簡潔幾何但可辨識、與教材內容一致、留在 x=900~1130 區域。"""
    tube_x0, tube_x1, tube_y0, tube_y1 = 930, 1060, 120, 560
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    od.rounded_rectangle([tube_x0, tube_y0, tube_x1, tube_y1], radius=22,
                         fill=(207, 216, 220, 120), outline=(236, 239, 241, 220), width=4)
    img2 = Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")
    d2 = ImageDraw.Draw(img2)
    cx = (tube_x0 + tube_x1) // 2
    mw, mh, my = 84, 46, 285
    d2.rectangle([cx - mw // 2, my, cx + mw // 2, my + mh], fill=(239, 83, 80))
    d2.rectangle([cx - mw // 2, my + mh, cx + mw // 2, my + mh * 2], fill=(66, 165, 245))
    f_ns = ImageFont.truetype(FONT_BOLD, 30)
    d2.text((cx - d2.textlength("N", font=f_ns) / 2, my + 5), "N", font=f_ns, fill="white")
    d2.text((cx - d2.textlength("S", font=f_ns) / 2, my + mh + 5), "S", font=f_ns, fill="white")
    for ey in (215, 470):
        d2.ellipse([cx - 78, ey - 20, cx + 78, ey + 20], outline=(255, 167, 38), width=6)
    d2.line([(cx, my - 18), (cx, my - 78)], fill=(255, 205, 210), width=10)
    d2.polygon([(cx - 16, my - 72), (cx + 16, my - 72), (cx, my - 108)], fill=(255, 205, 210))
    return img2


def main():
    c = CONFIG
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)

    # 漸層背景
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)],
               fill=tuple(int(c["bg_top"][i] + (c["bg_bottom"][i] - c["bg_top"][i]) * t) for i in range(3)))

    # 淡色裝飾圓
    for cx, cy, r, a in [(1080, 80, 150, 14), (120, 560, 180, 10), (1120, 540, 110, 12)]:
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(ov).ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255, a))
        img = Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")
    d = ImageDraw.Draw(img)

    f_chip = ImageFont.truetype(FONT_REG, 30)
    f_title = ImageFont.truetype(FONT_BOLD, 88)
    f_sub = ImageFont.truetype(FONT_BOLD, 46)
    f_en = ImageFont.truetype(FONT_REG, 32)
    f_tag = ImageFont.truetype(FONT_BOLD, 32)

    # 品牌 chip
    tw = d.textlength(c["brand_chip"], font=f_chip)
    d.rounded_rectangle([70, 62, 70 + tw + 56, 62 + 56], radius=28, fill=(255, 255, 255))
    d.text((98, 72), c["brand_chip"], font=f_chip, fill=c["bg_top"])

    # 標題群
    d.text((70, 180), c["title"], font=f_title, fill=(255, 255, 255))
    d.text((70, 306), c["subtitle"], font=f_sub, fill=(144, 202, 249))
    d.text((70, 380), c["english"], font=f_en, fill=(187, 222, 251))

    # 特色 chips
    x = 70
    for label, color in c["tags"]:
        tw = d.textlength(label, font=f_tag)
        d.rounded_rectangle([x, 496, x + tw + 52, 496 + 62], radius=31, fill=color)
        d.text((x + 26, 508), label, font=f_tag, fill=(255, 255, 255))
        x += int(tw) + 74

    # 右側主題插圖
    img = draw_theme_art(img, d)

    img.save(c["output"], "PNG", optimize=True)
    print("saved:", c["output"], img.size)


if __name__ == "__main__":
    main()
