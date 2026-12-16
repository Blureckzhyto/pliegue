Do two things to the existing PDFKit app:

---

1. BUNDLE POPPLER INSIDE THE APP (no external install required)

Download the Poppler Windows binaries from https://github.com/oschwartz10612/poppler-windows/releases and place the contents of the Library/bin folder into assets/poppler/.

Then, in core/pdf_tools.py and anywhere pdf2image is called, detect the bundled path at runtime:

    import sys, os
    from pathlib import Path

    def get_poppler_path():
        if getattr(sys, 'frozen', False):
            # Running as PyInstaller exe
            base = Path(sys._MEIPASS)
        else:
            base = Path(__file__).parent.parent
        poppler = base / "assets" / "poppler"
        if poppler.exists():
            return str(poppler)
        return None  # fallback: use system PATH

    POPPLER_PATH = get_poppler_path()

Pass poppler_path=POPPLER_PATH to every convert_from_path() call.

Update build.bat to include the poppler binaries in the PyInstaller bundle:
    --add-data "assets/poppler;assets/poppler"

After this change, PDF→JPG and Edit-PDF page preview must work out of the box on any Windows PC with no extra installation.

---

2. USE THE NEW LOGO

The files assets/logo.png and assets/icon.ico have already been replaced with the new design (black background, red dot-matrix style, "PDFKIT" text).

- Use assets/icon.ico as the window icon: set it in the main app window with window.iconbitmap("assets/icon.ico") (resolve the path relative to the script, not cwd)
- Use assets/logo.png in the sidebar header instead of plain text (resize to 40px height, keep aspect ratio, place above the "PDFKIT" title text or replace it)
- Use assets/icon.ico in build.bat for the --icon flag (it already is, just confirm it points to the new file)
- Rebuild the installer (run ISCC.exe installer.iss) so the new icon appears in the .exe, Desktop shortcut, and Add/Remove Programs entry
- Copy the final PDFKit_Setup.exe to C:\Users\blure\OneDrive\Escritorio\

Do not change any other UI or core logic.
