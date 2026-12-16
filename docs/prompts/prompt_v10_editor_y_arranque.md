Two things for PDFKit 1.3.7: (1) editor focus / delete fixes, (2) make the app open much faster. Rebuild exe + installer at the end and copy PDFKit_Setup.exe to C:\Users\blure\OneDrive\Escritorio\.

Don't open my personal PDFs without asking me first. Copies already used in tests/ and tools/release_check.py are fine.

---

## PART 1 — EDITOR: FOCUS AND DELETE

In the 1.3.5 investigation you found the most likely cause of "the text disappears":
- After opening a PDF, the first double click sometimes only SELECTS the text and does not open the inline editor (the window/canvas didn't have keyboard focus yet). My log showed 6 double clicks in a row with no confirmed edit.
- When that happens, what I type goes to the canvas, and Supr (and possibly Backspace) DELETES the whole selected element.

Required behavior:
1. Focus: clicking anywhere on the canvas gives it keyboard focus immediately. If the window is not active, the first click activates it AND is still processed as a normal click. Double click must ALWAYS open the inline editor on the first try. When the editor opens it gets focus (focus_force) with the caret at the clicked position.
2. Typing on a selected text (not in edit mode): open the inline editor on that element and insert the character at the end. Typing must never be lost or sent to the canvas.
3. Backspace on a selected text (not in edit mode): open the inline editor with the caret at the end and delete only the last character, never the whole element.
4. Supr on a selected ORIGINAL text of the PDF: delete it and show a toast "Texto eliminado — Deshacer" (5 s, Undo button, Ctrl+Z also works). For elements I added (text, images, shapes, signatures), Supr deletes directly, also with the Undo toast.
5. Every whole-element deletion is logged with its trigger (key, button, menu).
6. Keep everything from 1.3.5–1.3.6 (atomic edits, verification, error toasts, errores.log, NOMBRE clearing, button colors).

Tests (save them in tests/ like the others):
- Open a PDF and immediately double click a line, also with the window initially unfocused → editor opens on the first try.
- Select a line, type "x" → editor opens with "x" appended; Enter → text present.
- Select a line, Backspace → only the last character removed.
- Select an original line, Supr → removed, toast shown, Undo restores it exactly (same font and position).
- Add these cases to tools/release_check.py so they also run in the built exe.

---

## PART 2 — FASTER STARTUP

The app takes ~11–16 s to open. Goal: the window appears in under 2 s and is fully usable in under 4 s on a normal launch.

### Measure first
Measure cold start (first launch after reboot / after clearing the extraction) and warm start (second launch), from double click to window visible and to window usable. Use python -X importtime and a startup timer log to find what takes the time. Report before/after numbers.

### Likely fixes (apply what the measurements justify)
1. Switch PyInstaller from --onefile to --onedir. The onefile exe extracts ~350 MB to a temp folder on EVERY launch (and Windows Defender scans all of it); that is probably most of the delay. With --onedir the installer installs the folder once into Program Files and nothing is extracted at launch. Update build.bat, installer.iss (install the whole dist\PDFKit\ folder, shortcuts point to PDFKit.exe inside it, uninstaller removes the folder), post_build.ps1, tools/release_check.py and the README.
2. Show something instantly: a lightweight splash (logo + "Cargando…") within the first ~300 ms, closed when the main window is ready. Use PyInstaller's --splash or a minimal Tk window created before heavy imports.
3. Lazy imports: only import heavy libraries when a tool actually needs them, never at startup: pandas, camelot, cv2/opencv, pdf2docx, docx2pdf, python-pptx, openpyxl, reportlab, pytesseract, fontTools, weasyprint-related code, pikepdf, PyMuPDF (if possible), img2pdf, pillow_heif. Views should be created lazily when first opened, not all at startup.
4. Defer non-essential work until after the window is shown (after_idle / background thread): building the font index, rendering icons, checking for Poppler/Tesseract/Ghostscript/LibreOffice, reading Windows theme, cleaning caches.
5. Cache what can be cached between launches (rendered icons at the current DPI, font index) in %LOCALAPPDATA%\PDFKit\cache, invalidated by app version.
6. Exclude modules that are never used from the bundle (e.g. matplotlib, tkinter test modules, IPython, unused scipy parts if camelot allows it) to reduce size and scan time. Verify every tool still works after excluding.
7. Do NOT use UPX compression (it increases antivirus false positives and slows startup).

### Verification
- Report cold and warm startup times before and after, for the installed app.
- Run every tool once in the built app to confirm lazy imports didn't break anything (all suites + release_check against the built app).
- Confirm the installer now installs the folder, creates the shortcuts, shows the new icon, and the app opens from the Desktop shortcut.
- Installer size before/after.

---

## BUILD
1. build.bat (Python 3.11 explicitly), now --onedir.
2. installer.iss version 1.3.7, compile with ISCC.exe.
3. Do NOT run the silent uninstall test on my installed version. You can test the installer with a per-user install to a temporary folder only if it does not touch my installed copy; otherwise just verify it compiles.
4. python tests\run_all.py and tools\release_check.py against the built app.
5. Copy PDFKit_Setup.exe to C:\Users\blure\OneDrive\Escritorio\.

Note: going from onefile to onedir changes the install layout. Make sure installing 1.3.7 over 1.3.6 works cleanly (old single PDFKit.exe replaced/removed, shortcuts updated, no duplicate entries in "Agregar o quitar programas").
