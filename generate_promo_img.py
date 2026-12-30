from PIL import Image, ImageDraw, ImageFont
import os

# Create 1080x1080 square image (Facebook/Instagram Post)
img = Image.new('RGB', (1080, 1080), color='#FAF9F5')
draw = ImageDraw.Draw(img)

# Try loading fonts, fallback to default if not available
try:
    font_title = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 64)
    font_subtitle = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 36)
    font_badge = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 28)
    font_price = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 80)
except:
    font_title = font_subtitle = font_badge = font_price = ImageFont.load_default()

# Draw background accent card (White container)
draw.rounded_rectangle([80, 80, 1000, 1000], radius=40, fill='#FFFFFF', outline='#E2E8F0', width=4)

# Draw Orange Top Banner / Badge
draw.rounded_rectangle([150, 140, 930, 220], radius=20, fill='#FFF1EE')
draw.text((190, 165), "🔥 RAHASIA OMSET 10X LIPAT UNTUK UMKM", fill='#FF5722', font=font_badge)

# Draw Main Title
draw.text((150, 280), "1,000 AI PROMPTS", fill='#0F172A', font=font_title)
draw.text((150, 360), "PALING DICARI SELLER", fill='#FF5722', font=font_title)

# Draw features
features = [
    "✓ Khusus Kuliner, Fashion, Skincare & Jasa",
    "✓ Bikin Iklan TikTok & Meta dalam 5 Detik",
    "✓ Balas Chat Pembeli Otomatis via ChatGPT",
    "✓ Panduan Lengkap Pemula + Akses Selamanya"
]

y_pos = 480
for feat in features:
    draw.text((150, y_pos), feat, fill='#334155', font=font_subtitle)
    y_pos += 65

# Draw Price Box
draw.rounded_rectangle([150, 780, 930, 920], radius=25, fill='#0F172A')
draw.text((190, 810), "HANYA", fill='#94A3B8', font=font_badge)
draw.text((330, 795), "Rp10.000", fill='#FFFFFF', font=font_price)

# Save image
output_path = '/home/ubuntu/jualan-clone/promo_fb_1.png'
img.save(output_path)
print("Saved promo image to", output_path)
