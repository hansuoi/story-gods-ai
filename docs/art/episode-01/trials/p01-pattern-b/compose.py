"""第1話P01の試行原稿を、保存済みの3コマと台詞から組む。"""
from pathlib import Path
import argparse
from PIL import Image, ImageDraw, ImageFont, ImageOps

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser()
parser.add_argument("font", help="日本語TrueType/OpenTypeフォントのパス")
args = parser.parse_args()
paper = "#faf9f4"
ink = "#171b1c"
page = Image.new("RGB", (1200, 1550), paper)
draw = ImageDraw.Draw(page)

def panel(number, box):
    x, y, width, height = box
    with Image.open(root / f"panel-{number}.jpg") as source:
        page.paste(ImageOps.fit(source, (width, height), method=Image.Resampling.LANCZOS), (x, y))
    draw.rectangle((x, y, x + width - 1, y + height - 1), outline=ink, width=3)

def speech(box, phrase, tip, size):
    x0, y0, x1, y1 = box
    mid = (x0 + x1) // 2
    draw.polygon([(mid-12, y1-8), tip, (mid+14, y1-8)], fill=paper, outline=ink, width=3)
    draw.ellipse(box, fill=paper, outline=ink, width=3)
    font = ImageFont.truetype(args.font, size)
    draw.text((mid, (y0+y1)//2), phrase, font=font, fill=ink, anchor="mm")

panel(1, (32, 45, 1136, 668))
panel(2, (609, 735, 559, 745))
panel(3, (32, 735, 559, 745))
draw.rectangle((53, 64, 184, 111), fill=paper, outline=ink, width=2)
draw.text((119, 87), "2024年", fill=ink, font=ImageFont.truetype(args.font, 29), anchor="mm")
speech((723, 88, 1094, 186), "扉が開かない！", (679, 284), 39)
speech((862, 785, 1137, 886), "だれか……", (1105, 959), 39)
speech((51, 779, 469, 883), "開けりゃいいんだな？", (174, 953), 36)
draw.text((1154, 1512), "01", fill=ink, font=ImageFont.truetype(args.font, 24), anchor="rm")
page.save(root / "p01.jpg", quality=93, subsampling=0, optimize=True)
