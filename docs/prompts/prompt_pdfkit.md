Build a desktop PDF & image tools app in Python called "PDFKit". The app should run on Windows, use `customtkinter` for the UI, and replicate the following iLovePDF-style features entirely offline.

---

FEATURES TO IMPLEMENT:

PDF Tools:
- Merge PDF: select multiple PDFs, reorder them, merge into one
- Split PDF: split by page ranges, by every N pages, or by file size (in MB)
- Compress PDF: reduce file size with selectable quality (low / medium / high)
- Edit PDF: add text annotations, highlight, draw, add images, rotate/delete pages
- PDF to JPG: convert each page to a JPG image (selectable DPI)
- JPG to PDF: combine one or multiple images into a PDF

Conversions:
- PDF to Word (.docx): use pdf2docx
- Word to PDF: use docx2pdf
- PDF to Excel (.xlsx): use camelot-py or tabula-py for table extraction
- Excel to PDF: use openpyxl + reportlab or fallback to LibreOffice headless

Image Tools:
- Image Converter: convert between PNG, JPG, JPEG, WEBP, BMP, TIFF, HEIC (use Pillow + pillow-heif for HEIC support)
- Image Compressor: compress images with selectable quality, show before/after file size

---

UI DESIGN REQUIREMENTS:

- Dark/light mode toggle
- Sidebar navigation with icons for each tool category (PDF Tools, Conversions, Image Tools)
- Each tool opens in a main content panel, not a new window
- Drag & drop support for files in every tool
- Progress bar for long operations
- Output folder selector that remembers the last used path
- Show file size before and after processing
- Clean, modern look inspired by iLovePDF but as a native desktop app

---

TECHNICAL REQUIREMENTS:

- Python 3.11+
- customtkinter for UI
- pypdf or pikepdf for PDF manipulation
- pdf2docx for PDF to Word
- docx2pdf for Word to PDF
- camelot-py or tabula-py for PDF to Excel
- reportlab for Excel to PDF fallback
- pdf2image + poppler for PDF to JPG
- Pillow + pillow-heif for image operations
- img2pdf for JPG to PDF
- All processing must run in background threads so the UI never freezes
- Single requirements.txt with all dependencies
- Show clear error messages in the UI when a conversion fails, never raw tracebacks

---

PROJECT STRUCTURE:

pdfkit/
├── main.py               # entry point
├── requirements.txt
├── ui/
│   ├── app.py            # main window, sidebar, routing
│   ├── components/       # reusable widgets (file picker, progress bar, etc.)
│   └── views/            # one file per tool (merge.py, split.py, compress.py, etc.)
├── core/                 # business logic, no UI imports
│   ├── pdf_tools.py
│   ├── conversions.py
│   └── image_tools.py
└── assets/
    └── icons/

Keep UI and logic strictly separated: ui/ never does file processing, core/ never imports tkinter.
