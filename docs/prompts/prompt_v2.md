Apply three changes to the existing PDFKit app:

---

1. TRANSLATE EVERYTHING TO SPANISH

Every label, button, placeholder, tooltip, status message, warning, and error in the UI must be in Spanish. This includes:
- Sidebar navigation items
- Tool titles and descriptions
- Button text ("Seleccionar archivo", "Procesar", "Elegir carpeta", etc.)
- Status messages ("Procesando...", "Listo.", "Error al procesar el archivo.", etc.)
- Input field labels
- Home screen tool grid labels
- All strings in ui/ — do not touch core/ logic

---

2. PACKAGE AS A WINDOWS .EXE WITH TASKBAR PINNING

Use PyInstaller to produce a single-file Windows executable:

    pyinstaller --onefile --windowed --name PDFKit --icon=assets/icon.ico main.py

Requirements:
- Add a build.bat script at the project root that runs the full PyInstaller command with all necessary --add-data flags for assets/, and any hidden imports needed (customtkinter, PIL, pypdf, etc.)
- Include a proper icon: create a simple assets/icon.ico (a red dot on black background matches the UI style, 256x256, generated with Pillow if no existing icon is present)
- After the exe is built, automatically pin it to the taskbar using PowerShell:
    $shell = New-Object -ComObject Shell.Application
    $folder = $shell.Namespace("C:\path\to\dist")
    $item = $folder.ParseName("PDFKit.exe")
    $item.InvokeVerb("taskbarpin")
  Add this as a post_build.ps1 script and call it from build.bat after PyInstaller finishes
- The build output should be in dist/PDFKit.exe

---

3. REDESIGN THE UI — NOTHING PHONE STYLE

Replace the current customtkinter theme with a custom Nothing-inspired design system. Nothing OS design language: near-black backgrounds, dot-matrix / monospaced typography, red accents, brutalist minimalism, no rounded softness.

COLOR PALETTE (apply globally via a theme.py constants file):
    BG_PRIMARY     = "#0A0A0A"   # near black — main background
    BG_SECONDARY   = "#111111"   # slightly lighter — sidebar, cards
    BG_HOVER       = "#1A1A1A"   # hover states
    ACCENT         = "#FF2D2D"   # Nothing red — primary action buttons, active states
    ACCENT_DIM     = "#8B0000"   # dimmed red — secondary accents, borders on inactive
    TEXT_PRIMARY   = "#F5F5F5"   # near white
    TEXT_SECONDARY = "#888888"   # gray — subtitles, hints
    TEXT_ACCENT    = "#FF2D2D"   # red text for highlights
    BORDER         = "#222222"   # subtle card borders
    SUCCESS        = "#00FF88"   # green for success status
    WARNING        = "#FFB800"   # amber for warnings
    ERROR          = "#FF2D2D"   # red for errors

TYPOGRAPHY:
- Use "Courier New" or "Consolas" as the primary font (dot-matrix feel, always available on Windows)
- Title / tool name: size 18, bold
- Section labels: size 12, normal, TEXT_SECONDARY, ALL CAPS
- Body / inputs: size 13
- Status messages: size 12, monospaced

LAYOUT & COMPONENTS:
- Sidebar: 220px wide, BG_SECONDARY, no rounded corners, category labels in ALL CAPS with TEXT_SECONDARY color, active item has left red border (4px) + TEXT_ACCENT color
- Main content area: BG_PRIMARY, padding 32px
- Cards / tool panels: BG_SECONDARY background, 1px BORDER border, 0px border radius (sharp corners — nothing style has NO rounding)
- Buttons (primary): BG=ACCENT, text=black, bold, sharp corners, no border radius. On hover: slightly brighter red
- Buttons (secondary): BG=transparent, border=BORDER, text=TEXT_PRIMARY, sharp corners
- File drop zone: dashed 1px ACCENT_DIM border, BG_SECONDARY, center-aligned icon + "Arrastrá tu archivo aquí" in TEXT_SECONDARY. On drag-over: ACCENT border
- Progress bar: thin (6px height), ACCENT color fill, BG_SECONDARY track, sharp corners
- Input fields: BG="#0F0F0F", border=BORDER, text=TEXT_PRIMARY, sharp corners, focus border=ACCENT
- Theme toggle: replace with a minimal "◐ TEMA" text button that switches between dark (current) and a light variant (BG_PRIMARY=#F5F5F5, BG_SECONDARY=#E8E8E8, TEXT_PRIMARY=#0A0A0A, ACCENT stays red)
- Home screen grid: 3-column grid of tool cards, each card is a sharp-cornered BG_SECONDARY box with a large red icon/symbol on top, tool name in TEXT_PRIMARY, and a subtle BORDER border. On hover: BG_HOVER background

SPECIFIC DETAILS:
- Remove all CTk default rounded corners globally (set corner_radius=0 everywhere)
- Replace emoji icons in sidebar with simple text symbols or ASCII (e.g., "PDF" label blocks, "IMG", "↔" for conversions)
- Add a thin 1px ACCENT horizontal line under the app title in the sidebar
- Status bar at the bottom of the main panel: monospaced, TEXT_SECONDARY, shows last action

Do not change any core/ logic. Only ui/ and assets/ are affected by this change.
