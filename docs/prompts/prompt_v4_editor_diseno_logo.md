Three improvements to PDFKit: (1) a real PDF text editor that detects and preserves the original text style, (2) a softer, friendlier, animated design, (3) integrate a new logo that I will provide. Bump to version 1.3.0, rebuild the exe and installer, and copy PDFKit_Setup.exe to C:\Users\blure\OneDrive\Escritorio\ at the end.

Everything stays in Spanish, offline, with processing in background threads. Do not break any existing tool.

---

## PART 1 — REAL PDF TEXT EDITOR ("Editar PDF")

Current problem: the editor only overlays new text. It does not detect the existing text, new text never matches the original font/size/color, and elements cannot be moved. Goal: behave like a real PDF editor — click on existing text, edit it in place, and keep it looking identical.

### 1.1 Text detection

For pages with a text layer, use PyMuPDF:
    page.get_text("dict", flags=fitz.TEXT_PRESERVE_WHITESPACE)
For every block → line → span, keep: text, bbox, origin (baseline), font name, size, color, flags (bold/italic/serif/mono), rotation (line "dir"), and the xref of the embedded font (via page.get_fonts()).

For scanned pages with no text layer (or very little text), use the bundled Tesseract (already in assets/tesseract) with TSV/hOCR output to get word and line boxes. Estimate:
- size from the line's x-height/cap-height in points
- color by sampling the darkest pixel cluster inside each word box
- background color by sampling the pixels around the box
- font family: default to the closest generic (serif vs sans) by a simple heuristic; let the user change it
Show a small badge "Texto detectado por OCR" on those pages.

Group spans into editable units at line level, and let the user expand to paragraph (block) level for multi-line edits.

### 1.2 Editing UX

- Hovering over existing text shows a soft highlight around the line/block.
- Single click selects it (handles appear). Double click enters edit mode: an inline text widget appears exactly over the original text, prefilled, using the same font family, size (scaled by zoom), color, bold/italic. The original text is hidden while editing so there is no double rendering.
- A properties bar shows the detected style and lets the user change it: font family (dropdown), size, color, bold, italic, alignment.
- Paragraph edits wrap inside the original block width and keep the detected alignment and line spacing.
- Move: any element (existing text block, existing image, added text, added image, signature, shape) can be dragged to a new position. Arrow keys nudge 1pt (Shift+arrow 10pt).
- Resize: images and added elements resize from corner handles (Shift keeps aspect ratio).
- Order / layers: "Traer al frente", "Enviar atrás", "Subir", "Bajar" for every element, plus a collapsible layers panel listing the page elements in z-order, draggable to reorder.
- Delete with the Supr key.
- "Añadir texto": when the new text is placed near existing text, default to that text's style (so it matches the document automatically).
- Undo/redo for everything: Ctrl+Z / Ctrl+Y. Zoom: Ctrl+wheel and a zoom control (fit width, 50–300%).
- Page thumbnails strip on the left, with drag to reorder pages.
- Keep the existing tools (resaltar, dibujar, imagen, redactar, rotar, eliminar página) working inside the new editor.

### 1.3 Saving with fidelity

For every modified or moved original text unit:
1. Remove the original text only inside its bbox with a redaction:
       page.add_redact_annot(bbox, fill=<sampled background color or None>)
       page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_NONE)
   so images and vector graphics under the text are NOT damaged.
2. Re-insert the new text at the original baseline (or new position) with the same size, color and rotation, using insert_text for single lines and insert_htmlbox / TextWriter for paragraphs.

Font strategy, in this order:
1. Reuse the embedded font from the PDF (doc.extract_font(xref)) if it contains every glyph of the new text (check with fitz.Font(fontbuffer=...).has_glyph). Embedded fonts are often subsets, so this check is mandatory.
2. Otherwise map to the closest installed Windows font in C:\Windows\Fonts (Arial/Helvetica, Times New Roman/Times, Courier New/Courier, Calibri, Cambria, Segoe UI, Verdana, Georgia, Tahoma…), matching bold/italic variants.
3. Otherwise use a bundled fallback (the UI font from Part 2, or Noto Sans/Noto Serif, OFL).
When a substitution happens, show it in the properties bar: "Fuente sustituida: <original> → <usada>" so the user knows.

For moved images: re-insert the image xref at the new rect and remove the original placement. For OCR pages: cover the original word area with the sampled background color and write the new text on top.

### 1.4 Verification for the editor

Write automated tests with real PDFs (generated with ReportLab using several fonts, plus a scanned-style page):
- Edit one word in a line → re-extract: new text present, old text gone, font size within ±0.5pt, baseline within ±1pt, color identical, surrounding text and images untouched.
- Edit with a character missing from the subset font → falls back correctly and reports the substitution.
- Move a text block and an image → positions updated, nothing duplicated.
- Layer order changes are reflected in the saved PDF.
- OCR page: detected lines match the drawn text, edit is applied.
Also test the GUI end-to-end under a real mainloop and check screenshots.

---

## PART 2 — SOFTER, FRIENDLIER DESIGN WITH ANIMATIONS

### 2.1 Typography
Replace Segoe UI with a modern, friendly font. Bundle "Plus Jakarta Sans" (OFL) — fallback "Inter" (OFL) — in assets/fonts/ with their licenses.
Tkinter cannot use font files directly: register them at startup as private fonts on Windows with ctypes:
    ctypes.windll.gdi32.AddFontResourceExW(path, 0x10, 0)  # FR_PRIVATE
then reference the family name everywhere. Resolve paths via sys._MEIPASS when frozen. Verify the family is actually available (tkinter.font.families()) and fall back to Segoe UI if not.
Sizes: titles 22px semibold, section titles 15px semibold, body 14px, captions 12px. Monospace only for paths and file sizes.

### 2.2 Softer visual style (update ui/theme.py)
- Light sidebar instead of the dark one: background #F7F7FB, items with 10px radius, active item = soft red tint (#FDECEC) background + red text (#E5484D), no hard borders.
- Main background #FFFFFF, cards #FFFFFF with 1px #EEEEF3 border and 12–14px radius, generous spacing (24px gaps, 32px content padding).
- Primary red softened: #E5484D (hover #D93D42), pressed slightly darker. Buttons 10px radius, 40px height.
- Category colors as soft pastel tiles with a saturated icon: tile background ~12% tint of the category color, icon in the full color.
- Replace text symbols with real icons: use Lucide (ISC license) or Tabler (MIT) SVG icons, pre-rendered to PNG at 1x and 2x during development (store the PNGs in assets/icons/, do not render SVG at runtime), shown with CTkImage so they look crisp on high-DPI screens.
- Inputs 10px radius, soft focus ring (2px tint of the primary color).
- Enable DPI awareness at startup (ctypes.windll.shcore.SetProcessDpiAwareness(2)) so text and icons are not blurry on scaled displays.

### 2.3 Animations
Tkinter has no native animation system: build a small ui/anim.py helper based on after() with ease-out-cubic easing, ~60 fps, and cancellation of pending callbacks. Use it for:
- Hover: smooth color fade (~120 ms) on cards, sidebar items and buttons.
- Sidebar: the active-item highlight slides to the newly selected item (~180 ms).
- View change: the new view slides in from 12px below while its colors fade in from the background (~200 ms).
- Progress bar: smooth tween to the new value instead of jumping.
- Toast notifications: success/error/warning messages slide in at the bottom-right, auto-dismiss after 4 s, can be closed.
- Drop zone: gentle pulse of the border tint while a file is dragged over it.
- Buttons: brief press feedback.
Add a setting "Reducir animaciones" (persisted in settings.json) that disables all of them. Animations must never block the UI or run during heavy processing redraws.

---

## PART 3 — NEW LOGO (I WILL PROVIDE THE FILES)

Do NOT design or redraw the logo yourself. I will provide the final logo files in this conversation / in the project folder, most likely:
- logo_icon.png — the app icon, 1024×1024, transparent background
- logo_wordmark.png — horizontal icon + "PDFKit" name, transparent background, for light backgrounds
If you don't find them, stop and ask me for them before doing this part.

With those files:
1. Put them in assets/ and remove the old logo variants that are no longer used (keep a backup copy in assets/_old_logo/).
2. Regenerate assets/icon.ico from logo_icon.png with all sizes (16, 20, 24, 32, 40, 48, 64, 128, 256) using high-quality downscaling (LANCZOS), and apply a light sharpen to the 16–32px sizes so it stays crisp.
3. Pre-render the sidebar wordmark and the home-screen logo at 1x and 2x of their display size (no runtime downscaling) and show them with CTkImage.
4. Window and taskbar icon: set both iconbitmap (icon.ico) and iconphoto (PNG), and set an explicit AppUserModelID at startup:
       ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("PDFKit.App")
   so the taskbar shows the PDFKit icon instead of the generic Python one.
5. Use the new icon.ico for the exe (--icon in build.bat) and in installer.iss (SetupIconFile and shortcuts), so the installer, Desktop shortcut, Start Menu and "Agregar o quitar programas" all show the new logo.
6. Check with screenshots that the logo looks sharp in the sidebar, the home screen, the window title bar and the taskbar.

---

## PART 4 — BUILD

1. Add any new dependencies to requirements.txt and build.bat (fonts and icons via --add-data "assets/fonts;assets/fonts" and "assets/icons;assets/icons").
2. Run build.bat (use Python 3.11 explicitly, as before).
3. Update installer.iss to version 1.3.0 and compile it with ISCC.exe.
4. Do a silent install/uninstall test.
5. Copy PDFKit_Setup.exe to C:\Users\blure\OneDrive\Escritorio\, replacing the previous one.

Report briefly at the end what was done, any deviations and why, and the test results.
