from PIL import Image, ImageDraw, ImageFont
import os

os.makedirs("assets/minecraft/font", exist_ok=True)

def make_button(filename, color_bg, color_border, text):
    w, h = 160, 44
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    d.rounded_rectangle([2, 2, w-3, h-3], radius=10,
                        fill=color_bg, outline=color_border, width=3)

    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 18)
    except:
        font = ImageFont.load_default()

    bbox = d.textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    d.text(((w - tw) / 2, (h - th) / 2 - 2), text, fill=(0, 0, 0, 255), font=font)

    img.save(f"assets/minecraft/font/{filename}")

make_button("gabung_room.png", (245, 130, 32, 255), (180, 90, 20, 255), "Gabung room")
make_button("buat_room.png",   (250, 210, 50, 255), (190, 150, 20, 255), "Buat room")
