import os
import subprocess
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOGO_PATH = os.path.join(BASE_DIR, 'frontend', 'public', 'logo.png')
DOCX_OUT = os.path.join(BASE_DIR, 'PANDUAN_INSTALASI_DAN_PENGGUNAAN_GEOECON_INSIGHT.docx')
HTML_OUT = os.path.join(BASE_DIR, 'PANDUAN_INSTALASI_DAN_PENGGUNAAN_GEOECON_INSIGHT.html')
PDF_OUT = os.path.join(BASE_DIR, 'PANDUAN_INSTALASI_DAN_PENGGUNAAN_GEOECON_INSIGHT.pdf')

CHROME_PATHS = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"
]

def set_cell_background(cell, hex_color):
    shading_elm = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    cell._tc.get_or_add_tcPr().append(shading_elm)

def set_cell_margins(cell, top=120, bottom=120, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def create_docx():
    doc = docx.Document()
    
    # Page setup (A4, 1 inch margins)
    for section in doc.sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)
        section.page_width = Inches(8.27)
        section.page_height = Inches(11.69)
        
        # Header & Footer
        header = section.header
        hp = header.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        hrun = hp.add_run("GeoEcon Insight Platform — Panduan Instalasi & Penggunaan")
        hrun.font.name = "Calibri"
        hrun.font.size = Pt(8.5)
        hrun.font.color.rgb = RGBColor(120, 130, 120)
        
        footer = section.footer
        fp = footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        frun = fp.add_run("Dokumentasi Resmi Prototype | Badan Pusat Statistik (Susenas 2024–2025)")
        frun.font.name = "Calibri"
        frun.font.size = Pt(8.5)
        frun.font.color.rgb = RGBColor(140, 140, 140)

    # Styles setup
    style_normal = doc.styles['Normal']
    style_normal.font.name = 'Calibri'
    style_normal.font.size = Pt(11)
    style_normal.font.color.rgb = RGBColor(30, 41, 35)

    # --- COVER / TITLE BLOCK ---
    title_p = doc.add_paragraph()
    title_p.paragraph_format.space_before = Pt(20)
    title_p.paragraph_format.space_after = Pt(4)
    title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    if os.path.exists(LOGO_PATH):
        logo_run = title_p.add_run()
        logo_run.add_picture(LOGO_PATH, width=Inches(1.3))
        title_p = doc.add_paragraph()
        title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER

    main_title = title_p.add_run("PANDUAN LENGKAP INSTALASI & PENGOPERASIAN")
    main_title.font.name = "Arial"
    main_title.font.size = Pt(22)
    main_title.font.bold = True
    main_title.font.color.rgb = RGBColor(26, 77, 61) # Deep Forest Green

    sub_p = doc.add_paragraph()
    sub_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    sub_p.paragraph_format.space_after = Pt(16)
    sub_run = sub_p.add_run("GeoEcon Insight Platform — Sistem Intelijen Geodata Ekonomi Berbasis Susenas BPS 2024–2025")
    sub_run.font.name = "Calibri"
    sub_run.font.size = Pt(12)
    sub_run.font.italic = True
    sub_run.font.color.rgb = RGBColor(100, 110, 100)

    # Metadata Badge Box
    meta_table = doc.add_table(rows=1, cols=1)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    meta_cell = meta_table.cell(0, 0)
    set_cell_background(meta_cell, "F2F5F3")
    set_cell_margins(meta_cell, top=140, bottom=140, left=200, right=200)
    
    mp = meta_cell.paragraphs[0]
    mp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    m_run = mp.add_run("Versi Rilis: v2.0.0 (Stabil)   |   Status: Prototype Siap Uji   |   Lingkungan: Windows / Mac / Linux")
    m_run.font.size = Pt(9.5)
    m_run.font.bold = True
    m_run.font.color.rgb = RGBColor(35, 83, 71)

    doc.add_paragraph().paragraph_format.space_after = Pt(12)

    # Helper function for headings
    def add_h1(text):
        h = doc.add_paragraph()
        h.paragraph_format.space_before = Pt(18)
        h.paragraph_format.space_after = Pt(6)
        r = h.add_run(text)
        r.font.name = "Arial"
        r.font.size = Pt(15)
        r.font.bold = True
        r.font.color.rgb = RGBColor(26, 77, 61)
        return h

    def add_h2(text):
        h = doc.add_paragraph()
        h.paragraph_format.space_before = Pt(12)
        h.paragraph_format.space_after = Pt(4)
        r = h.add_run(text)
        r.font.name = "Arial"
        r.font.size = Pt(12.5)
        r.font.bold = True
        r.font.color.rgb = RGBColor(189, 104, 73) # Terracotta
        return h

    def add_p(text, bold_prefix=None, space_after=6):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = 1.15
        if bold_prefix:
            br = p.add_run(bold_prefix)
            br.font.bold = True
            br.font.color.rgb = RGBColor(30, 41, 35)
        r = p.add_run(text)
        r.font.color.rgb = RGBColor(40, 50, 45)
        return p

    def add_code_block(code_text):
        tbl = doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        c = tbl.cell(0, 0)
        set_cell_background(c, "F8F7F2")
        set_cell_margins(c, top=100, bottom=100, left=160, right=160)
        p = c.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(code_text)
        r.font.name = "Consolas"
        r.font.size = Pt(9.5)
        r.font.color.rgb = RGBColor(40, 60, 50)
        doc.add_paragraph().paragraph_format.space_after = Pt(4)

    def add_callout(text, title="CATATAN PENTING"):
        tbl = doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        c = tbl.cell(0, 0)
        set_cell_background(c, "EBF3EE")
        set_cell_margins(c, top=120, bottom=120, left=160, right=160)
        p = c.paragraphs[0]
        p.paragraph_format.space_after = Pt(2)
        tr = p.add_run(f"📌 {title}: ")
        tr.font.bold = True
        tr.font.size = Pt(9.5)
        tr.font.color.rgb = RGBColor(26, 77, 61)
        r = p.add_run(text)
        r.font.size = Pt(9.5)
        r.font.color.rgb = RGBColor(30, 60, 45)
        doc.add_paragraph().paragraph_format.space_after = Pt(4)

    # --- BAB 1: PENDAHULUAN ---
    add_h1("1. Pendahuluan & Ringkasan Solusi")
    add_p(
        "GeoEcon Insight Platform adalah sistem intelijen geodata ekonomi interaktif yang mengolah dan menyajikan analisis spasial pengeluaran konsumsi per kapita sebulan antarprovinsi di Indonesia. Platform ini memadukan pengeluaran makanan versus bukan makanan, mengukur disparitas tahun 2024–2025, memvalidasi fenomena empiris Hukum Engel, serta mengelompokkan 38 provinsi ke dalam 4 Kuadran Kebijakan Konsumsi.",
        bold_prefix="Deskripsi Platform: "
    )
    add_p(
        "Seluruh data nominal dan proporsi bersumber resmi dari Badan Pusat Statistik (BPS) Republik Indonesia melalui Survei Sosial Ekonomi Nasional (Susenas) 2024–2025. Sistem menyediakan fitur transparansi penuh di mana pengguna dapat memverifikasi metadata dan mengunduh berkas CSV asli BPS langsung dari antarmuka platform.",
        bold_prefix="Integritas Data: "
    )

    # --- BAB 2: PRASYARAT SISTEM ---
    add_h1("2. Prasyarat Sistem (System Requirements)")
    add_p("Sebelum menjalankan aplikasi, pastikan komputer telah terpasang perangkat lunak berikut:")

    req_table = doc.add_table(rows=5, cols=3)
    req_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    headers = ["Komponen", "Versi Minimum", "Keterangan"]
    for i, h in enumerate(headers):
        cell = req_table.cell(0, i)
        set_cell_background(cell, "1A4D3D")
        set_cell_margins(cell, top=100, bottom=100, left=120, right=120)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h)
        r.font.bold = True
        r.font.size = Pt(10)
        r.font.color.rgb = RGBColor(255, 255, 255)

    req_data = [
        ("Python", "3.10 atau 3.11", "Wajib centang opsi 'Add Python to PATH' saat instalasi."),
        ("Node.js & npm", "Node 18+ (Rekomendasi 20 LTS / 22 LTS)", "Dibutuhkan untuk build dan dev server antarmuka web."),
        ("Sistem Operasi", "Windows 10/11, macOS, Linux", "Dioptimalkan dengan skrip runner otomatis untuk Windows."),
        ("Koneksi Internet", "Diperlukan saat instalasi pertama", "Untuk download dependensi dan rendering peta tile Leaflet.")
    ]

    for row_idx, data in enumerate(req_data, start=1):
        bg = "FFFFFF" if row_idx % 2 != 0 else "F9F8F5"
        for col_idx, text in enumerate(data):
            cell = req_table.cell(row_idx, col_idx)
            set_cell_background(cell, bg)
            set_cell_margins(cell, top=80, bottom=80, left=120, right=120)
            p = cell.paragraphs[0]
            r = p.add_run(text)
            r.font.size = Pt(9.5)
            if col_idx == 0:
                r.font.bold = True

    doc.add_paragraph().paragraph_format.space_after = Pt(8)

    # --- BAB 3: METODE 1 (OTOMATIS) ---
    add_h1("3. Metode 1: Menjalankan Otomatis (1-Klik Runner — Direkomendasikan)")
    add_p(
        "Platform ini telah dirancang dengan arsitektur runner pintar yang mengotomatisasi seluruh siklus startup (pemeriksaan environment, instalasi paket, peluncuran daemon FastAPI, peluncuran Vite dev server, healthcheck polling, dan pembukaan otomatis browser).",
        bold_prefix="Kemudahan Operasional: "
    )

    add_h2("Langkah Menjalankan di Windows:")
    add_p("Buka folder utama proyek di File Explorer, kemudian:")
    add_p("Cukup klik ganda (double-click) pada file run_app.bat.", bold_prefix="1. Menggunakan File Batch: ")
    add_p("Atau buka PowerShell di folder proyek dan jalankan perintah: .\\run_app.bat atau .\\run_app.ps1", bold_prefix="2. Menggunakan PowerShell: ")

    add_code_block("# Jalankan skrip runner dari PowerShell:\n.\\run_app.bat\n\n# Atau skrip PowerShell terintegrasi:\n.\\run_app.ps1")

    add_callout(
        "Saat run_app.bat dieksekusi, sistem secara otomatis mengecek ketersediaan Python 3.10+ dan Node.js. Skrip membuat virtual environment terisolasi (.venv), mengunduh pustaka jika belum ada, memverifikasi kesehatan server via /api/health, lalu membuka browser ke http://localhost:5173 tanpa perlu konfigurasi manual apa pun.",
        title="MEKANISME KERJA RUNNER"
    )

    # --- BAB 4: METODE 2 (MANUAL) ---
    add_h1("4. Metode 2: Menjalankan Manual (Mode Pengembang / Developer)")
    add_p("Jika Anda ingin menjalankan server backend dan frontend di terminal terpisah untuk tujuan pemantauan log atau pengembangan kode, ikuti langkah berikut:")

    add_h2("A. Menjalankan Backend (FastAPI)")
    add_p("Buka Terminal 1 dan arahkan ke direktori backend:")
    add_code_block("cd backend\n\n# 1. Buat virtual environment (hanya perlu sekali)\npython -m venv --system-site-packages .venv\n\n# 2. Aktifkan virtual environment\n# Di Windows:\n.venv\\Scripts\\activate\n# Di macOS/Linux:\nsource .venv/bin/activate\n\n# 3. Pasang dependensi pustaka\npip install -r requirements.txt\n\n# 4. Jalankan server Uvicorn\nuvicorn app.main:app --host 127.0.0.1 --port 8000 --reload")
    add_p("Backend akan aktif di alamat: http://127.0.0.1:8000 (Dokumentasi Swagger di: http://127.0.0.1:8000/docs).", bold_prefix="Status: ")

    add_h2("B. Menjalankan Frontend (React + Vite)")
    add_p("Buka Terminal 2 dan arahkan ke direktori frontend:")
    add_code_block("cd frontend\n\n# 1. Pasang dependensi npm (hanya perlu sekali)\nnpm install\n\n# 2. Jalankan development server Vite\nnpm run dev")
    add_p("Frontend akan aktif di alamat: http://localhost:5173", bold_prefix="Status: ")

    # --- BAB 5: DAFTAR URL & ENDPOINT ---
    add_h1("5. Daftar Akses URL & Endpoint API")
    add_p("Berikut adalah tabel referensi URL layanan yang aktif saat prototype berjalan:")

    url_table = doc.add_table(rows=7, cols=3)
    url_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    u_headers = ["Layanan / Endpoint", "Alamat URL", "Fungsi & Deskripsi"]
    for i, h in enumerate(u_headers):
        cell = url_table.cell(0, i)
        set_cell_background(cell, "1A4D3D")
        set_cell_margins(cell, top=100, bottom=100, left=120, right=120)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h)
        r.font.bold = True
        r.font.size = Pt(10)
        r.font.color.rgb = RGBColor(255, 255, 255)

    urls_data = [
        ("Dashboard Utama", "http://localhost:5173", "Antarmuka grafis interaktif pengguna (Vite React UI)."),
        ("Dokumentasi Swagger", "http://127.0.0.1:8000/docs", "Dokumentasi interaktif OpenAPI / Swagger UI."),
        ("Dokumentasi ReDoc", "http://127.0.0.1:8000/redoc", "Dokumentasi spesifikasi teknis API alternatif."),
        ("Healthcheck API", "http://127.0.0.1:8000/api/health", "Pemeriksaan kesiapan server & status 38 provinsi."),
        ("Metadata Sumber BPS", "http://127.0.0.1:8000/api/sources", "Daftar berkas CSV mentah & tautan katalog BPS."),
        ("Data GeoJSON Spasial", "http://127.0.0.1:8000/api/geojson", "Data batas wilayah poligon Indonesia ter-enrich.")
    ]

    for row_idx, data in enumerate(urls_data, start=1):
        bg = "FFFFFF" if row_idx % 2 != 0 else "F9F8F5"
        for col_idx, text in enumerate(data):
            cell = url_table.cell(row_idx, col_idx)
            set_cell_background(cell, bg)
            set_cell_margins(cell, top=80, bottom=80, left=120, right=120)
            p = cell.paragraphs[0]
            r = p.add_run(text)
            r.font.size = Pt(9.5)
            if col_idx == 0:
                r.font.bold = True
            elif col_idx == 1:
                r.font.name = "Consolas"
                r.font.color.rgb = RGBColor(35, 83, 71)

    doc.add_paragraph().paragraph_format.space_after = Pt(8)

    # --- BAB 6: FITUR DAN CARA PAKAI ---
    add_h1("6. Panduan Pengoperasian Fitur Prototype")
    add_p("Aplikasi memiliki 7 bagian fungsional utama yang dapat dinavigasi melalui menu atas:")
    add_p("Menampilkan metrik agregat nasional (rata-rata per kapita per bulan, rasio disparitas wilayah tertinggi vs terendah, proporsi pangan nasional 49.42%, serta animasi interaktif orbit emblem.", bold_prefix="1. Tab Ikhtisar (Hero & KPI Grid): ")
    add_p("Peta tematik Leaflet 38 provinsi dengan opsi pewarnaan berdasarkan Pengeluaran Total, Porsi Pangan, Pertumbuhan YoY, atau Kuadran. Dilengkapi tombol zoom instan pulau (Sumatera, Jawa, Kalimantan, Sulawesi, Papua) serta fitur auto-fly saat provinsi dipilih.", bold_prefix="2. Tab Peta (Choropleth Spasial): ")
    add_p("Visualisasi perbandingan perubahan pengeluaran nominal 2024 ke 2025 (YoY) per provinsi untuk memantau pergeseran pengeluaran makanan dan non-makanan.", bold_prefix="3. Tab Perubahan (Tren YoY): ")
    add_p("Scatter plot kurva Hukum Engel yang memvalidasi korelasi terbalik antara total pendapatan/pengeluaran dengan proporsi konsumsi makanan.", bold_prefix="4. Tab Pola Konsumsi (Hukum Engel): ")
    add_p("Matriks klasifikasi Kuadran I (Rentan Konsumsi), Kuadran II (Tekanan Pangan Tinggi), Kuadran III (Transisi Konsumsi), dan Kuadran IV (Konsumsi Non-Pangan Besar).", bold_prefix="5. Tab Kelompok (Matriks 4 Kuadran): ")
    add_p("Alat simulasi aritmetis intervensi kebijakan publik. Pengguna dapat menggeser slider efisiensi logistik pangan (-%) dan stimulus pendapatan (+%) untuk melihat proyeksi perpindahan kuadran wilayah.", bold_prefix="6. Tab Simulasi (Policy Impact Simulator): ")
    add_p("Tabel komparasi komprehensif seluruh 38 provinsi dengan fitur pencarian teks instan, pengurutan kolom dinamis, filter kuadran, serta tombol 'Unduh CSV Analisis' untuk mengunduh dataset olahan.", bold_prefix="7. Tab Data & Unduh: ")

    # --- BAB 7: TROUBLESHOOTING ---
    add_h1("7. Panduan Pemecahan Masalah (Troubleshooting)")
    
    add_h2("Kendala A: Tampilan Browser Menampilkan 'Sedang menghubungkan ke server backend...'")
    add_p("Penyebab: Backend FastAPI memerlukan waktu 2–4 detik pada startup pertama untuk memuat 3 file CSV besar dan menghitung regresi spasial.")
    add_p("Solusi: Cukup tunggu 2–3 detik, frontend memiliki sistem auto-reconnect otomatis yang akan me-refresh data tanpa perlu tindakan manual.")

    add_h2("Kendala B: Error 'Port 8000 atau 5173 is already in use'")
    add_p("Penyebab: Ada proses latar belakang aplikasi sebelumnya yang belum tertutup sempurna.")
    add_p("Solusi: Jalankan perintah PowerShell berikut untuk membersihkan port:")
    add_code_block("# Hentikan proses yang memakai port 8000:\nGet-Process -Id (Get-NetTCPConnection -LocalPort 8000).OwningProcess -ErrorAction SilentlyContinue | Stop-Process -Force\n\n# Hentikan proses yang memakai port 5173:\nGet-Process -Id (Get-NetTCPConnection -LocalPort 5173).OwningProcess -ErrorAction SilentlyContinue | Stop-Process -Force")

    add_h2("Kendala C: Python / Node.js Tidak Ditemukan")
    add_p("Pastikan Anda telah menginstal Python 3.10+ dari python.org dan mencentang 'Add Python to PATH'. Setelah instalasi selesai, buka jendela terminal / CMD yang baru agar variabel PATH terbaca.")

    # Save DOCX
    doc.save(DOCX_OUT)
    print(f"[OK] Word Document created: {DOCX_OUT}")

def create_html_and_pdf():
    # Read logo base64 if possible
    import base64
    logo_base64 = ""
    if os.path.exists(LOGO_PATH):
        with open(LOGO_PATH, "rb") as f:
            logo_base64 = "data:image/png;base64," + base64.b64encode(f.read()).decode("utf-8")

    html_content = f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="UTF-8">
<title>Panduan Instalasi & Penggunaan GeoEcon Insight</title>
<style>
  @page {{
    size: A4;
    margin: 20mm 18mm 20mm 18mm;
    @bottom-center {{
      content: "Halaman " counter(page);
      font-size: 8pt;
      font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
      color: #888;
    }}
  }}
  body {{
    font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
    color: #1e2923;
    line-height: 1.55;
    font-size: 10pt;
    margin: 0;
    padding: 0;
    background: #fff;
  }}
  .header-cover {{
    text-align: center;
    padding-bottom: 22px;
    border-bottom: 2px solid #e2ded4;
    margin-bottom: 24px;
  }}
  .logo-img {{
    width: 82px;
    height: 82px;
    border-radius: 50%;
    margin-bottom: 12px;
    box-shadow: 0 4px 12px rgba(26,77,61,0.15);
  }}
  h1 {{
    font-size: 19pt;
    font-weight: 800;
    color: #1a4d3d;
    margin: 0 0 8px 0;
    letter-spacing: -0.02em;
  }}
  .subtitle {{
    font-size: 10.5pt;
    color: #616e64;
    margin: 0 0 14px 0;
  }}
  .badge-bar {{
    display: inline-block;
    background: #f0f4f1;
    border: 1px solid #d4dfd7;
    border-radius: 20px;
    padding: 5px 16px;
    font-size: 8.5pt;
    font-weight: 600;
    color: #235347;
  }}
  h2 {{
    font-size: 12.5pt;
    font-weight: 700;
    color: #1a4d3d;
    border-left: 4px solid #1a4d3d;
    padding-left: 10px;
    margin: 22px 0 10px 0;
    page-break-after: avoid;
  }}
  h3 {{
    font-size: 10.5pt;
    font-weight: 700;
    color: #bd6849;
    margin: 14px 0 6px 0;
    page-break-after: avoid;
  }}
  p {{
    margin: 0 0 8px 0;
    text-align: justify;
  }}
  .code-box {{
    background: #f7f6f1;
    border: 1px solid #e5e1d3;
    border-radius: 6px;
    padding: 10px 14px;
    font-family: "Consolas", "Courier New", monospace;
    font-size: 8.5pt;
    color: #254234;
    margin: 8px 0 12px 0;
    white-space: pre-wrap;
    line-height: 1.4;
  }}
  .callout {{
    background: #f2f7f4;
    border-left: 4px solid #347a5f;
    border-radius: 0 6px 6px 0;
    padding: 10px 14px;
    margin: 12px 0;
    font-size: 9pt;
    color: #224738;
  }}
  .callout strong {{
    color: #164232;
  }}
  table {{
    width: 100%;
    border-collapse: collapse;
    margin: 12px 0 16px 0;
    font-size: 8.8pt;
  }}
  th {{
    background: #1a4d3d;
    color: #ffffff;
    font-weight: 600;
    text-align: left;
    padding: 7px 10px;
    border: 1px solid #1a4d3d;
  }}
  td {{
    padding: 7px 10px;
    border: 1px solid #e0ddd2;
    vertical-align: top;
  }}
  tr:nth-child(even) td {{
    background: #faf9f5;
  }}
  .mono {{
    font-family: "Consolas", monospace;
    font-weight: 600;
    color: #1e5a45;
  }}
  .footer-note {{
    margin-top: 30px;
    padding-top: 12px;
    border-top: 1px solid #e5e2d6;
    text-align: center;
    font-size: 8pt;
    color: #7b857d;
  }}
  .page-break {{
    page-break-before: always;
  }}
</style>
</head>
<body>

<div class="header-cover">
  {'<img src="' + logo_base64 + '" class="logo-img" alt="GeoEcon Logo" />' if logo_base64 else ''}
  <h1>PANDUAN LENGKAP INSTALASI & PENGOPERASIAN</h1>
  <div class="subtitle">GeoEcon Insight Platform — Sistem Intelijen Geodata Ekonomi Berbasis Susenas BPS 2024–2025</div>
  <div class="badge-bar">Versi 2.0.0 (Stabil) • Status: Siap Uji Prototype • Multi-Platform: Windows / Mac / Linux</div>
</div>

<h2>1. Pendahuluan & Ringkasan Solusi</h2>
<p><strong>GeoEcon Insight Platform</strong> adalah sistem intelijen geodata ekonomi interaktif yang mengolah dan menyajikan analisis spasial pengeluaran konsumsi per kapita sebulan antarprovinsi di Indonesia. Platform ini memadukan pengeluaran makanan versus bukan makanan, mengukur disparitas tahun 2024–2025, memvalidasi fenomena empiris Hukum Engel, serta mengelompokkan 38 provinsi ke dalam 4 Kuadran Kebijakan Konsumsi.</p>
<p>Seluruh dataset nominal dan proporsi bersumber resmi dari <strong>Badan Pusat Statistik (BPS) Republik Indonesia</strong> hasil <em>Survei Sosial Ekonomi Nasional (Susenas) 2024–2025</em>. Sistem menyediakan fitur transparansi data penuh di mana pengguna dapat melihat metadata resmi serta mengunduh berkas CSV asli BPS langsung dari antarmuka web maupun API.</p>

<h2>2. Prasyarat Sistem (System Requirements)</h2>
<p>Pastikan perangkat Anda memenuhi spesifikasi perangkat lunak berikut sebelum menjalankan aplikasi:</p>
<table>
  <thead>
    <tr>
      <th style="width: 22%;">Komponen</th>
      <th style="width: 28%;">Versi Minimum</th>
      <th style="width: 50%;">Keterangan & Petunjuk</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Python</strong></td>
      <td>3.10 atau 3.11</td>
      <td>Wajib mencentang opsi <em>"Add Python to PATH"</em> saat instalasi di Windows.</td>
    </tr>
    <tr>
      <td><strong>Node.js & npm</strong></td>
      <td>18+ (Rekomendasi 20 LTS / 22 LTS)</td>
      <td>Diperlukan untuk instalasi paket frontend dan menjalankan development server Vite.</td>
    </tr>
    <tr>
      <td><strong>Sistem Operasi</strong></td>
      <td>Windows 10/11, macOS, Linux</td>
      <td>Tersedia skrip runner otomatis (.bat dan .ps1) khusus lingkungan Windows.</td>
    </tr>
    <tr>
      <td><strong>Koneksi Internet</strong></td>
      <td>Diperlukan saat instalasi pertama</td>
      <td>Untuk mengunduh pustaka npm/pip dan memuat tile basemap peta Leaflet.</td>
    </tr>
  </tbody>
</table>

<h2>3. Metode 1: Menjalankan Otomatis (1-Klik Runner — Direkomendasikan)</h2>
<p>Proyek telah dilengkapi dengan skrip runner pintar yang mengotomatisasi seluruh siklus startup (pemeriksaan environment, instalasi paket, peluncuran daemon FastAPI, peluncuran Vite dev server, healthcheck polling, dan pembukaan otomatis browser).</p>

<h3>Cara Menjalankan di Windows:</h3>
<p>1. Buka folder utama proyek di File Explorer.</p>
<p>2. <strong>Klik ganda (double-click) pada file <code>run_app.bat</code></strong>, atau buka terminal PowerShell dan ketik:</p>
<div class="code-box">.\\run_app.bat
# Atau skrip PowerShell terintegrasi:
.\\run_app.ps1</div>

<div class="callout">
  <strong>📌 MEKANISME KERJA RUNNER OTOMATIS:</strong><br/>
  Skrip secara mandiri memeriksa ketersediaan Python 3.10+ dan Node.js. Skrip membuat virtual environment terisolasi (<code>.venv</code>), memasang dependensi jika belum ada, memverifikasi kesehatan server via endpoint <code>/api/health</code>, dan baru meluncurkan browser ke <code>http://localhost:5173</code> setelah backend siap 100%.
</div>

<h2>4. Metode 2: Menjalankan Manual (Mode Pengembang / Developer)</h2>
<p>Jika Anda ingin menjalankan server backend dan frontend di jendela terminal terpisah untuk memantau log secara real-time:</p>

<h3>A. Terminal 1 — Backend (FastAPI)</h3>
<div class="code-box">cd backend

# 1. Buat virtual environment (hanya perlu sekali)
python -m venv --system-site-packages .venv

# 2. Aktifkan virtual environment
# Di Windows:
.venv\\Scripts\\activate
# Di macOS / Linux:
source .venv/bin/activate

# 3. Pasang dependensi pustaka
pip install -r requirements.txt

# 4. Jalankan server Uvicorn
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload</div>
<p><strong>Status:</strong> Backend aktif di <span class="mono">http://127.0.0.1:8000</span> (Dokumentasi Swagger di <span class="mono">http://127.0.0.1:8000/docs</span>).</p>

<h3>B. Terminal 2 — Frontend (React + Vite)</h3>
<div class="code-box">cd frontend

# 1. Pasang dependensi npm (hanya perlu sekali)
npm install

# 2. Jalankan development server Vite
npm run dev</div>
<p><strong>Status:</strong> Antarmuka frontend aktif di <span class="mono">http://localhost:5173</span>.</p>

<div class="page-break"></div>

<h2>5. Daftar Akses URL & Endpoint API</h2>
<table>
  <thead>
    <tr>
      <th style="width: 25%;">Layanan / Endpoint</th>
      <th style="width: 32%;">Alamat URL</th>
      <th style="width: 43%;">Fungsi & Deskripsi</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Dashboard Utama</strong></td>
      <td class="mono">http://localhost:5173</td>
      <td>Antarmuka grafis interaktif pengguna (Vite React UI).</td>
    </tr>
    <tr>
      <td><strong>Dokumentasi Swagger</strong></td>
      <td class="mono">http://127.0.0.1:8000/docs</td>
      <td>Dokumentasi interaktif OpenAPI / Swagger UI.</td>
    </tr>
    <tr>
      <td><strong>Dokumentasi ReDoc</strong></td>
      <td class="mono">http://127.0.0.1:8000/redoc</td>
      <td>Dokumentasi spesifikasi teknis API alternatif.</td>
    </tr>
    <tr>
      <td><strong>Healthcheck Status</strong></td>
      <td class="mono">http://127.0.0.1:8000/api/health</td>
      <td>Pemeriksaan kesiapan server & status 38 provinsi.</td>
    </tr>
    <tr>
      <td><strong>Metadata Sumber BPS</strong></td>
      <td class="mono">http://127.0.0.1:8000/api/sources</td>
      <td>Daftar berkas CSV mentah & tautan katalog BPS.</td>
    </tr>
    <tr>
      <td><strong>Data GeoJSON Spasial</strong></td>
      <td class="mono">http://127.0.0.1:8000/api/geojson</td>
      <td>Data batas wilayah poligon Indonesia ter-enrich.</td>
    </tr>
  </tbody>
</table>

<h2>6. Panduan Pengoperasian Fitur Utama</h2>
<p>Platform memiliki 7 bagian fungsional utama yang dapat dinavigasi melalui menu bilah atas:</p>
<p><strong>1. Tab Ikhtisar (Hero & KPI Grid):</strong> Menampilkan metrik agregat nasional (rata-rata per kapita per bulan, rasio disparitas wilayah tertinggi vs terendah, proporsi pangan nasional 49.42%), serta animasi interaktif orbit emblem.</p>
<p><strong>2. Tab Peta (Choropleth Spasial):</strong> Peta tematik Leaflet 38 provinsi dengan opsi pewarnaan berdasarkan Pengeluaran Total, Porsi Pangan, Pertumbuhan YoY, atau Kuadran. Dilengkapi tombol zoom instan pulau (Sumatera, Jawa, Kalimantan, Sulawesi, Papua) serta fitur auto-fly saat provinsi dipilih.</p>
<p><strong>3. Tab Perubahan (Tren YoY):</strong> Visualisasi perbandingan perubahan pengeluaran nominal 2024 ke 2025 (YoY) per provinsi untuk memantau pergeseran pengeluaran makanan dan non-makanan.</p>
<p><strong>4. Tab Pola Konsumsi (Hukum Engel):</strong> Scatter plot kurva Hukum Engel yang memvalidasi korelasi terbalik antara total pendapatan/pengeluaran dengan proporsi konsumsi makanan.</p>
<p><strong>5. Tab Kelompok (Matriks 4 Kuadran):</strong> Matriks klasifikasi Kuadran I (Rentan Konsumsi), Kuadran II (Tekanan Pangan Tinggi), Kuadran III (Transisi Konsumsi), dan Kuadran IV (Konsumsi Non-Pangan Besar).</p>
<p><strong>6. Tab Simulasi (Policy Impact Simulator):</strong> Alat simulasi aritmetis intervensi kebijakan publik. Pengguna dapat menggeser slider efisiensi logistik pangan (-%) dan stimulus pendapatan (+%) untuk melihat proyeksi perpindahan kuadran wilayah.</p>
<p><strong>7. Tab Data & Unduh:</strong> Tabel komparasi komprehensif seluruh 38 provinsi dengan fitur pencarian teks instan, pengurutan kolom dinamis, filter kuadran, serta tombol "Unduh CSV Analisis" untuk mengunduh dataset olahan.</p>

<h2>7. Panduan Pemecahan Masalah (Troubleshooting)</h2>
<h3>A. Tampilan Browser Menampilkan "Sedang menghubungkan ke server backend..."</h3>
<p><strong>Penyebab:</strong> Backend FastAPI memerlukan waktu 2–4 detik pada startup pertama untuk memuat 3 file CSV besar dan menghitung matriks spasial.<br/>
<strong>Solusi:</strong> Cukup tunggu 2–3 detik, frontend memiliki sistem auto-reconnect otomatis yang akan me-refresh data tanpa perlu tindakan manual.</p>

<h3>B. Error "Port 8000 atau 5173 is already in use"</h3>
<p><strong>Penyebab:</strong> Ada proses latar belakang aplikasi sebelumnya yang belum tertutup sempurna.<br/>
<strong>Solusi:</strong> Jalankan perintah PowerShell berikut untuk membersihkan port:</p>
<div class="code-box">Get-Process -Id (Get-NetTCPConnection -LocalPort 8000).OwningProcess -ErrorAction SilentlyContinue | Stop-Process -Force
Get-Process -Id (Get-NetTCPConnection -LocalPort 5173).OwningProcess -ErrorAction SilentlyContinue | Stop-Process -Force</div>

<h3>C. Python / Node.js Tidak Ditemukan</h3>
<p>Pastikan Anda telah menginstal Python 3.10+ dari python.org dan mencentang "Add Python to PATH". Setelah instalasi selesai, buka jendela terminal / CMD yang baru agar variabel PATH terbaca.</p>

<div class="footer-note">
  GeoEcon Insight Platform © 2026 • Dokumentasi Resmi Panduan Pengguna & Pengembang Prototype
</div>

</body>
</html>"""

    with open(HTML_OUT, "w", encoding="utf-8") as f:
        f.write(html_content)
    print(f"[OK] HTML document created: {HTML_OUT}")

    # Convert HTML to PDF using Chrome Headless
    chrome_binary = None
    for p in CHROME_PATHS:
        if os.path.exists(p):
            chrome_binary = p
            break

    if chrome_binary:
        cmd = [
            chrome_binary,
            "--headless=new",
            "--disable-gpu",
            "--run-all-compositor-stages-before-draw",
            f"--print-to-pdf={PDF_OUT}",
            HTML_OUT
        ]
        res = subprocess.run(cmd, capture_output=True, text=True)
        if os.path.exists(PDF_OUT) and os.path.getsize(PDF_OUT) > 1000:
            print(f"[OK] PDF Document created successfully: {PDF_OUT} ({os.path.getsize(PDF_OUT)} bytes)")
        else:
            print(f"[WARN] Chrome headless returned: {res.returncode}, stderr: {res.stderr}")
    else:
        print("[WARN] Chrome or Edge not found for PDF conversion.")

if __name__ == '__main__':
    create_docx()
    create_html_and_pdf()
