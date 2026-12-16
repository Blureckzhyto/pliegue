Two major changes to PDFKit: (1) full UI redesign to a clean modern light style, (2) add 12 new tools. After everything is done, rebuild the exe and installer and copy to C:\Users\blure\OneDrive\Escritorio\.

---

## PART 1 — UI REDESIGN

Replace the current Nothing-style dark theme with a clean, modern, light design. Keep the logo (assets/logo.png and icon.ico) but adapt it for a light background.

### New design system (replace ui/theme.py entirely)

    BG_PRIMARY     = "#FFFFFF"
    BG_SECONDARY   = "#F5F6FA"
    BG_HOVER       = "#ECEEF5"
    SIDEBAR_BG     = "#1E1E2E"      # dark sidebar, light content area
    SIDEBAR_TEXT   = "#A0A3B1"
    SIDEBAR_ACTIVE = "#FFFFFF"
    SIDEBAR_ACCENT = "#E53935"      # red left border on active item

    TEXT_PRIMARY   = "#1A1A2E"
    TEXT_SECONDARY = "#6B7080"
    TEXT_MUTED     = "#9CA3AF"

    ACCENT         = "#E53935"      # red — primary buttons
    ACCENT_HOVER   = "#C62828"
    ACCENT_LIGHT   = "#FFEBEE"      # red tint for icon backgrounds

    SUCCESS        = "#2E7D32"
    SUCCESS_BG     = "#E8F5E9"
    WARNING        = "#F57C00"
    WARNING_BG     = "#FFF3E0"
    ERROR          = "#C62828"
    ERROR_BG       = "#FFEBEE"
    INFO           = "#1565C0"
    INFO_BG        = "#E3F2FD"

    BORDER         = "#E2E4EC"
    BORDER_STRONG  = "#C8CAD4"

    # Category colors (for icons and category headers)
    CAT_ORDENAR    = "#E53935"   # red
    CAT_OPTIMIZAR  = "#43A047"   # green
    CAT_CONVERTIR_A   = "#FB8C00"  # orange
    CAT_CONVERTIR_DESDE = "#8E24AA" # purple
    CAT_EDITAR     = "#1E88E5"   # blue
    CAT_SEGURIDAD  = "#00ACC1"   # teal

### Typography
- Font: "Segoe UI" (always available on Windows), fallback "Arial"
- Title: 18px, weight 600
- Category labels: 11px, ALL CAPS, TEXT_MUTED, weight 600, letter-spacing 1px
- Body: 14px, weight 400
- Buttons: 13px, weight 600
- Status: 12px, monospaced for file sizes/paths, regular for messages

### Layout
- Sidebar: 240px, SIDEBAR_BG background, dark. Category labels in SIDEBAR_TEXT ALL CAPS. Active item: white text + 3px left red border + slight BG_HOVER tint. No icons needed — clean text navigation.
- Main panel: BG_PRIMARY, 40px padding
- Cards: BG_SECONDARY background, 1px BORDER border, border-radius 8px (subtle rounding — modern not brutal)
- Home grid: 4 columns of tool cards. Each card: white bg, 1px border, 8px radius, colored square icon (category color bg, white symbol text inside), tool name in TEXT_PRIMARY 14px, hover lifts with box-shadow "0 2px 8px rgba(0,0,0,0.08)". Cards grouped visually by category with a category header label.
- Buttons primary: ACCENT bg, white text, 6px radius, 12px horizontal padding
- Buttons secondary: transparent bg, BORDER border, TEXT_PRIMARY text, 6px radius
- Drop zone: BG_SECONDARY bg, 2px dashed BORDER border, 8px radius, center icon + "Arrastrá tu archivo aquí" in TEXT_MUTED. On drag-over: ACCENT_LIGHT bg, ACCENT border.
- Progress bar: 6px height, ACCENT fill, BG_SECONDARY track, 3px radius
- Input fields: BG_PRIMARY bg, 1px BORDER border, 6px radius, TEXT_PRIMARY text. Focus: ACCENT border.
- Status bar: bottom of content, BG_SECONDARY, 1px top border, TEXT_MUTED, 12px

### Sidebar structure (new categories and order)
    ORDENAR PDF
      Unir PDF
      Dividir PDF
      Extraer páginas       ← NEW
      Eliminar páginas
      Ordenar páginas       ← NEW
    
    OPTIMIZAR PDF
      Comprimir PDF
      Reparar PDF           ← NEW
      OCR PDF               ← NEW
    
    CONVERTIR A PDF
      JPG a PDF
      Word a PDF
      PowerPoint a PDF      ← NEW
      Excel a PDF
      HTML a PDF            ← NEW
    
    CONVERTIR DESDE PDF
      PDF a JPG
      PDF a Word
      PDF a PowerPoint      ← NEW
      PDF a Excel
      PDF a PDF/A           ← NEW
    
    EDITAR PDF
      Rotar PDF             ← NEW (standalone)
      Números de página     ← NEW
      Marca de agua
      Recortar PDF          ← NEW
      Editar PDF
      Formularios PDF
    
    EDITAR & FIRMAR
      Firmar PDF
      Proteger PDF
      Desproteger PDF
      Censurar PDF
      Comparar PDF          ← NEW

Remove the theme toggle — the new design is light only (cleaner, no complexity).

---

## PART 2 — NEW TOOLS

Implement these 12 new tools. All in Spanish, all run in background threads, all use the output folder setting.

---

### 1. Extraer páginas
Select a PDF, enter page ranges (e.g. "1,3,5-8"), extract only those pages to a new PDF.
Use pypdf. Validate ranges before processing.

---

### 2. Ordenar páginas
Load a PDF, display a scrollable grid of page thumbnails (render with pdf2image + bundled Poppler).
User drags thumbnails to reorder. Buttons: Mover arriba / Mover abajo / Eliminar.
Save reordered PDF with pypdf.

---

### 3. Reparar PDF
Try to open a potentially corrupted PDF with pikepdf (which is more tolerant than pypdf).
Save a clean copy. Show which issues were recovered (if pikepdf reports them).
If pikepdf can't open it either, show a clear error.

---

### 4. OCR PDF

Make scanned (image-only) PDFs searchable by adding a text layer.

Use pytesseract + Tesseract. Bundle Tesseract binaries:
- Download Tesseract Windows portable build from https://github.com/UB-Mannheim/tesseract/releases
- Place binaries in assets/tesseract/
- At runtime: pytesseract.pytesseract.tesseract_cmd = str(get_asset_path("tesseract/tesseract.exe"))
- Include in build.bat: --add-data "assets/tesseract;assets/tesseract"

Language selection: dropdown with Español, Inglés, Ambos (spa+eng). Download and bundle spa.traineddata and eng.traineddata.

Process: pdf2image converts each page to image → tesseract extracts text → reportlab creates a new PDF with invisible text layer over original image.

Show progress per page: "Procesando página X de N..."

---

### 5. PowerPoint a PDF
Use python-pptx to read the file + reportlab to render slides as PDF pages.
Alternatively, if LibreOffice is detected on the system, use it as a higher-quality fallback:
    libreoffice --headless --convert-to pdf file.pptx
Show a note if quality is limited due to complex slide layouts.

---

### 6. HTML a PDF
Use weasyprint to convert HTML files or URLs to PDF.
Input options: file picker for .html files OR a URL text field.
Add weasyprint to requirements.txt and --collect-all weasyprint to build.bat.

---

### 7. PDF a PowerPoint
Convert each PDF page to an image (pdf2image), then insert each image as a full-slide background in a new .pptx file (python-pptx).
Note in UI: "El texto no será editable. Para texto editable, el PDF original debe tener texto seleccionable."

---

### 8. PDF a PDF/A
Convert to PDF/A-1b (archival format) using reportlab + pypdf.
Process: extract each page as image fallback, re-embed with PDF/A metadata (XMP, OutputIntent).
If Ghostscript is detected on the system, use it for higher compliance:
    gs -dPDFA -dBATCH -dNOPAUSE -sColorConversionStrategy=UseDeviceIndependentColor \
       -sDEVICE=pdfwrite -dPDFACompatibilityPolicy=1 -sOutputFile=out.pdf in.pdf
Show compliance level achieved (PDF/A-1b basic or full).

---

### 9. Rotar PDF (standalone tool)
Simple tool: load PDF, show page list with current rotation, set rotation per page or all pages (0°, 90°, 180°, 270°), save.
Different from the rotate button inside the editor — this is batch rotation without opening the editor.

---

### 10. Números de página
Add page numbers to a PDF using reportlab overlay.
Options:
- Posición: Pie de página centrado / Pie derecho / Pie izquierdo / Encabezado centrado
- Comenzar desde: number input (default 1)
- Formato: "1", "Página 1", "1 / N", "Página 1 de N"
- Font size, color picker
- Aplicar a: Todas / Rango

---

### 11. Recortar PDF
Adjust the crop box / media box of each page.
UI: show a preview of the page, let user drag crop handles on all 4 sides, or enter exact margins (top, bottom, left, right in mm).
Apply to: current page only / all pages.
Use pypdf to set the CropBox.

---

### 12. Comparar PDF
Compare two PDFs and highlight differences.
Two modes:
- TEXTO: extract text from both with pypdf, show a side-by-side diff with changed lines highlighted in red (removed) and green (added). Use Python's difflib.
- VISUAL: render each page of both PDFs as images (pdf2image), compute pixel diff with Pillow (ImageChops.difference), save highlighted diff pages as a new PDF.
User picks which mode. Show page count warning if PDFs have different page counts.

---

## PART 3 — BUILD

1. Add all new dependencies to requirements.txt: pytesseract, weasyprint, python-pptx (already present?), Pillow (already present)
2. Update build.bat with:
   --add-data "assets/tesseract;assets/tesseract"
   --collect-all weasyprint
   --hidden-import pytesseract
3. Run build.bat
4. Run ISCC.exe installer.iss (update version to 1.2.0 in installer.iss)
5. Copy PDFKit_Setup.exe to C:\Users\blure\OneDrive\Escritorio\

Do not break any existing tools. Do not remove Poppler bundling or the logo.
