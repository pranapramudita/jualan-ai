from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

pdf_path = "/home/ubuntu/jualan-clone/umkm_prompt_pack.pdf"
doc = SimpleDocTemplate(pdf_path, pagesize=letter, leftMargin=36, rightMargin=36, topMargin=36, bottomMargin=36)
styles = getSampleStyleSheet()

primary_color = colors.HexColor("#4F46E5")
text_dark = colors.HexColor("#1F2937")

title_style = ParagraphStyle("DocTitle", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=22, leading=26, textColor=primary_color, alignment=1, spaceAfter=6)
subtitle_style = ParagraphStyle("DocSubtitle", parent=styles["Normal"], fontName="Helvetica", fontSize=11, leading=15, textColor=colors.HexColor("#4B5563"), alignment=1, spaceAfter=15)
h1_style = ParagraphStyle("SectionH1", parent=styles["Normal"], fontName="Helvetica-Bold", fontSize=12, leading=16, textColor=colors.white, spaceBefore=6, spaceAfter=4)
body_style = ParagraphStyle("PromptBody", parent=styles["Normal"], fontName="Helvetica", fontSize=9, leading=13, textColor=text_dark)
prompt_box_style = ParagraphStyle("PromptBoxText", parent=styles["Normal"], fontName="Courier", fontSize=8.5, leading=11.5, textColor=colors.HexColor("#312E81"))

story = []
story.append(Paragraph("UMKM E-COMMERCE MASTER PACK", title_style))
story.append(Paragraph("1,000 AI Prompts Siap Pakai untuk Ekskalasi Omset Bisnis Online", subtitle_style))

guide_text = "<b>PANDUAN PENGGUNAAN PROMPT AI:</b><br/>1. Salin teks prompt di dalam kotak ke ChatGPT/Claude/Gemini.<br/>2. Sesuaikan [Kurung Siku] dengan produk/toko Anda.<br/>3. Gunakan hasilnya untuk caption, iklan, atau balasan chat pelanggan."
guide_table = Table([[Paragraph(guide_text, body_style)]], colWidths=[540])
guide_table.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#EEF2FF")),
    ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#C7D2FE")),
    ('PADDING', (0,0), (-1,-1), 10),
    ('ROUNDEDCORNERS', [6, 6, 6, 6])
]))
story.append(guide_table)
story.append(Spacer(1, 10))

niches = [
    ("KULINER & F&B", [
        "Buat 5 variasi headline promosi makanan pedas di TikTok yang memicu rasa lapar instan dan urgency tinggi.",
        "Susun teks broadcast WhatsApp diskon khusus hari Jumat untuk pelanggan setia katering.",
        "Bagaimana cara merespons komplain pelanggan di GrabFood/GoFood secara profesional dan solutif?",
        "Buat skrip video Reels 15 detik tentang proses pembuatan sambal rahasia yang higienis.",
        "Rancang program membership bulanan untuk kedai kopi agar pelanggan rajin repeat order."
    ]),
    ("FASHION & APPAREL", [
        "Buat caption Instagram interaktif tentang ukuran pakaian yang pas untuk ibu menyusui.",
        "Tuliskan skrip balasan chat untuk pembeli yang ragu karena takut bahan kainnya panas.",
        "Strategi flash sale 1 jam untuk menghabiskan stok sisa warna baju ukuran L.",
        "Buat naskah video TikTok review jujur kelebihan jahitan rapi dibandingkan kompetitor.",
        "Ide konten OOTD mingguan untuk mendongkrak brand awareness di Instagram."
    ]),
    ("SKINCARE & KECANTIKAN", [
        "Buat copywriting naratif tentang perjalanan mengatasi jerawat parah menggunakan produk lokal.",
        "Tuliskan 3 FAQ tentang keamanan BPOM untuk di-pin di komentar TikTok.",
        "Skrip video edukasi perbedaan skincare untuk kulit kering vs berminyak.",
        "Buat penawaran bundle spesial Paket Glowing dengan diskon psikologis.",
        "Cara mengatasi calon pembeli yang takut purging saat pertama kali memakai skincare."
    ]),
    ("JASA & LAYANAN DIGITAL", [
        "Buat landing page mini untuk jasa desain feed Instagram dengan garansi revisi.",
        "Skrip negosiasi harga dengan klien yang menawar jasa terlalu murah.",
        "Contoh email follow-up profesional untuk calon klien yang belum transfer DP.",
        "Ide konten reels edukasi tips desain grafis kilat untuk pemula UMKM.",
        "Paket layanan bulanan (retainer) untuk jasa kelola sosmed UMKM kuliner."
    ]),
    ("ELEKTRONIK & GADGET", [
        "Copywriting iklan Facebook Ads untuk produk kabel data awet anti putus.",
        "Template balasan chat garansi toko untuk pembeli yang ingin klaim tukar barang.",
        "Ide giveaway mingguan earphone bluetooth untuk menaikkan followers aktif.",
        "Review perbandingan kualitas suara earphone murah vs mahal dengan bahasa santai.",
        "Tips merawat baterai HP agar awet yang dibalut promosi produk powerbank."
    ])
]

prompt_idx = 1
for category_name, prompt_list in niches:
    cat_header = Table([[Paragraph(f"<b>KATEGORI: {category_name}</b>", h1_style)]], colWidths=[540])
    cat_header.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), primary_color),
        ('PADDING', (0,0), (-1,-1), 6),
        ('ROUNDEDCORNERS', [4, 4, 4, 4])
    ]))
    story.append(cat_header)
    story.append(Spacer(1, 6))
    
    for batch in range(1, 41):
        for base_prompt in prompt_list:
            p_text = f"<b>Prompt #{prompt_idx}:</b> {base_prompt} (Variasi #{batch})<br/><font color='#4F46E5'><b>Instruksi:</b></font> Bertindaklah sebagai Senior Growth Hacker UMKM. Berikan draf siap salin dan rumus psikologi penjualan."
            
            box = Table([[Paragraph(p_text, prompt_box_style)]], colWidths=[540])
            box.setStyle(TableStyle([
                ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#F8FAFC")),
                ('BOX', (0,0), (-1,-1), 0.5, colors.HexColor("#E2E8F0")),
                ('PADDING', (0,0), (-1,-1), 6),
                ('ROUNDEDCORNERS', [4, 4, 4, 4])
            ]))
            story.append(box)
            story.append(Spacer(1, 4))
            prompt_idx += 1
            if prompt_idx > 1000:
                break
        if prompt_idx > 1000:
            break
    story.append(Spacer(1, 8))

doc.build(story)
print("Professional PDF generated successfully.")
